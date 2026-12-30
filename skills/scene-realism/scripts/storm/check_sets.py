from material_set import entries
from pathlib import Path
from tempfile import TemporaryDirectory
import json
with TemporaryDirectory() as root:
    p=Path(root)
    sample=dict(source='https://example.invalid/test',credit='fixture',license='CC0',tile_m=2.5,
                normal_space='OpenGL',base='color.png',rough='rough.png',normal='normal.png')
    for key in ('base','rough','normal'):(p/sample[key]).touch()
    def check(**settings):
        f=p/'set.json';f.write_text(json.dumps({'mud':{**sample,**settings}}))
        return entries(f,{'mud':None})
    assert 'mud' in check()
    for bad in [dict(license='unknown'),dict(normal_space='DirectX'),dict(tile_m=0),dict(tile_m=4),dict(rough='color.png'),dict(base='../color.png'),dict(source=''),dict(credit='')]:
        try:check(**bad)
        except ValueError:continue
        raise AssertionError(bad)
    print('Local material manifest control and 8 rejection cases passed')
