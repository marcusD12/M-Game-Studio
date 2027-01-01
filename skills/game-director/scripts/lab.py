"""Private loopback only. No project or external server required."""
import json,shutil,tempfile,subprocess as sp,time,socket
from pathlib import Path
HERE=Path(__file__).resolve().parent

def lab(repeats,judge):
    exe=shutil.which("godot") or shutil.which("godot4")
    if not exe:raise FileNotFoundError("Godot 4 missing")
    with tempfile.TemporaryDirectory() as work:
        Path(work,'project.godot').write_text('config_version=5\n[application]\nconfig/name="RealisticGameLab"\n')
        for n in ('net.gd','inputs.gd'):shutil.copy(HERE/n,work)
        cmd=[exe,'--headless','--path',work,'--script']
        output=sp.check_output(cmd+['inputs.gd'],timeout=15,text=True)
        probe=json.loads(output.split('PROBE ')[1].splitlines()[0])
        yield ('synthetic pads',probe==dict(polled=True,before=[],devices=[0,1,2,3]),probe)
        for rep in range(repeats):
            for form in ('raw','normalized'):
                for mode in ('clean','retry','duplicate','diverge'):
                    ps={}
                    with socket.socket(socket.AF_INET,socket.SOCK_DGRAM) as sock:
                        sock.bind(('127.0.0.1',0))
                        port=str(sock.getsockname()[1])
                    try:
                        for role in ['host','c1','c2','c3']:
                            ps[role]=sp.Popen(cmd+['net.gd','--',role,port,mode,form],stdout=sp.PIPE,stderr=sp.STDOUT,text=True)
                            if role=='host':time.sleep(.35)
                        logs={k:v.communicate(timeout=14)[0] for k,v in ps.items()}
                        if any(v.returncode for v in ps.values()):raise RuntimeError(str(logs)[:1500])
                        states={k:json.loads(v.split('STATE ')[1].splitlines()[0]) for k,v in logs.items()}
                        events=[json.loads(l[6:]) for l in logs['host'].splitlines() if l.startswith('EVENT ')]
                        data=dict(states=states,events=events)
                        actual=judge(data)
                        retries={line for line in logs['host'].splitlines() if line.startswith('RETRY ')}
                        if mode=='retry' and len(retries)!=3:raise RuntimeError('missing peer retry evidence')
                        expected={'clean':'pass','retry':'pass','duplicate':'event_error','diverge':'disagree'}[mode]
                        yield (f'{rep+1} {form} {mode}',actual==expected,dict(expected=expected,observed=actual,retrying_peers=len(retries),evidence=data))
                    finally:
                        for proc in ps.values():
                            if proc.poll() is None:proc.kill();proc.wait()
