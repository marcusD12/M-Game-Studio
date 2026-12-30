"""Run with Python 3.10+ without -O. Uses disposable metadata fixtures."""
from director import suite
from pathlib import Path
import tempfile,json
if not __debug__:raise RuntimeError('Assertions required')
with tempfile.TemporaryDirectory() as td:
    dest=Path(td)/'test.json'
    scene=dict(engine='CYCLES',meshes=1,solids=1,materials=1,lights=1,views=[dict(frame=1,depth=[1,2],centers=1)],missing_images=[],review=[])
    jobs=[dict(tool='scene3d',data=s) for s in (scene,dict(scene,review=['missing camera']),dict(scene,views=[]),dict(scene,missing_images=['leaf.png']),dict(scene,materials=0))]
    jobs.extend([{},dict(tool='scene3d',file='absent.json'),dict(tool='scene3d',data=scene,limits={'meshes':0}),dict(tool='scene3d',data=scene,limits={'meshes':2})])
    dest.write_text(json.dumps(dict(schema=1,build='test',scenario='preflight',checks=jobs)))
    assert [v[1] for v in suite(dest)]==['measured','fail','incomplete','fail','fail','incomplete','blocked','fail','pass']
    print('9 dashboard cases passed')
    flags=dict(scene,art_review=['Inspect acceleration'])
    c=dict(name='motion',weight=1,rating=4,evidence='test')
    jobs=[dict(tool='scene3d',data=flags,limits={'meshes':2}),dict(tool='scene3d',data=flags,limits={'meshes':0}),dict(tool='scene3d',data=dict(scene,views=scene['views']*2)),dict(tool='scene3d',data=dict(scene,art_review='invalid')),dict(tool='quality',data=dict(criteria=[c,c])),dict(tool='quality',data=dict(criteria=[dict(c,human_required=True,required=True,rating=None)]))]
    dest.write_text(json.dumps(dict(schema=1,build='test',scenario='review',checks=jobs)))
    assert [v[1] for v in suite(dest)]==['measured','fail','incomplete','incomplete','incomplete','blocked']
    print('6 cinematic review cases passed')
