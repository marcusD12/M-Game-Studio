from forest import STAGES
from director import summarize
from copy import deepcopy
from pathlib import Path
def fixture():
    d=dict(first=1,count=300,fps=30,slip_limit_m=.01,runs={},wipes=[[i,i+21] for i in range(20,300,50)])
    for i,k in enumerate(STAGES):
        frames=d['runs'][k]=[]
        for j in range(300):
            x=round(j/30,6)
            feet={s:dict(point=[0,(j+offset)//30,0],down=(j+offset)%30<17,wet=s=='R') for s,offset in [('L',0),('R',15)]}
            frames.append(dict(frame=j+1,camera=[1,0,0,0,0,1,0,x-4.7,0,0,1,2.4,0,0,0,1],root=[0,x,0],
                         vfov=64,pose=str(j%30),layers=STAGES[1:i+1],feet=feet,splashes=['R'] if i>=4 and j%30==15 else []))
    return d
if __name__=='__main__':
    if not __debug__:raise RuntimeError('assertions required')
    base=fixture()
    def test(d):return summarize('forest_replay',d,Path)[0]
    assert test(base)=='measured'
    for fault in ('missing','offset','leak','timing','NaN','camera','pose','slide','splash','lens','root'):
        d=deepcopy(base);r=d['runs']['textures'][2]
        if fault=='missing':d['runs']['sky'].pop()
        if fault=='offset':r['frame']+=1
        if fault=='leak':r['layers'].append('rain')
        if fault=='timing':d['wipes'][0][1]+=1
        if fault=='NaN':r['camera'][0]=float('nan')
        if fault=='camera':r['camera'][3]=.1
        if fault=='pose':r['pose']='wrong'
        if fault=='slide':
            for run in d['runs'].values():run[2]['feet']['L']['point'][0]=.0744
        if fault=='splash':d['runs']['rain'][15]['splashes']=[]
        if fault=='lens':r['vfov']=63
        if fault=='root':r['root'][0]=1
        try:status=test(d)
        except ValueError:status='incomplete'
        assert status==('incomplete' if fault in ('missing','offset','leak','timing','NaN') else 'fail'),fault
    print('forest control and eleven faults OK')
    import tempfile
    from PIL import Image
    from compare import compare
    with tempfile.TemporaryDirectory() as folder:
        root=Path(folder)
        old=Image.new('RGB',(84,2),'black');new=Image.new('RGB',(84,2),'white')
        old.save(root/'old.png');new.save(root/'new.png')
        base.update(pixels=[],band_px=1)
        for a,b in base['wipes']:
            group=[];base['pixels'].append(group)
            for i in range(22):
                im=old.copy();im.paste(new.crop((0,0,i*4,2)),(0,0));name=f'{a+i}.png'
                im.save(root/name)
                group.append(dict(frame=a+i,before='old.png',after='new.png',output=name))
        assert summarize('forest_replay',base,root.joinpath)[0]=='measured'
        new.save(root/'22.png')
        assert summarize('forest_replay',base,root.joinpath)[0]=='fail'
        pairs=[dict(frame=1,before='old.png',after='new.png')]
        assert compare(dict(pairs=pairs),root.joinpath)['coverage']=='selected samples only'
        try:compare(dict(pairs=pairs,first=1,count=2),root.joinpath)
        except ValueError:pass
        else:raise AssertionError('missing pair accepted')
        print('132 transition frames, leak rejection and pair coverage passed')
