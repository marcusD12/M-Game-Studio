from PIL import Image
from regions import regions
from pathlib import Path
import tempfile
def test():
    with tempfile.TemporaryDirectory() as td:
        root=Path(td)
        im=Image.new('RGB',(96,96));im.save(root/'a.png')
        for x in range(0,96,12):im.paste('white',(x,0,x+6,96))
        im.save(root/'b.png')
        a=dict(name='tower',frame=1,file='a.png',box=[0,0,96,96])
        def run(*samples):return regions(dict(samples=list(samples)),lambda x:root/x)
        assert run(a)['max_quiet_tiles']==16
        assert run(dict(a,file='b.png'))['max_quiet_tiles']==0
        for cases in [(a,a),(dict(a,box=[0,0,29,60]),),()]:
            try:run(*cases)
            except ValueError:continue
            raise AssertionError(cases)
        print('5 region checks passed')
if __name__=='__main__':test()
