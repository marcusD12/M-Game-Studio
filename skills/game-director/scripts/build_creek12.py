"""Rebuild Crossing from the three original scene data files, never from legacy audio or code."""
from pathlib import Path
import hashlib,shutil,sys
def build(src,dst):
    root=Path(__file__).resolve().parent
    signed={'shot.js':'a0591fa6a792bce5fe670bbeedd3a55c407b76e0c19e26afa2dbdc8aa6a7cb4a',
    'truck.js':'4b95ae99d4ff645d031ad02e4f121524d55898ec7f2db93da4d53f53ff5b343d',
    'skin.js':'43207e3084326bbc3fa4aacb63f602c2bb6c2aaee2102b93e3d5fffc6e75eb8a'}
    for k,h in signed.items():
        if hashlib.sha256((src/k).read_bytes()).hexdigest()!=h:raise ValueError('Different geometry version: '+k)
    names='walk.js river12.js actor12.js creek.js foley0.js foley1.js foley2.js spatial12.js performance.js crossing_test.js Audition.html check.html'.split()
    dst.mkdir(parents=True,exist_ok=False)
    for k in signed:shutil.copyfile(src/k,dst/k)
    for k in names:shutil.copyfile(root/k,dst/k)
    shutil.copyfile(root/'crossing12.html',dst/'index.html')
if __name__=='__main__':
    if len(sys.argv)!=3:raise SystemExit('python build_creek12.py SCENE_FOLDER NEW_FOLDER')
    build(Path(sys.argv[1]),Path(sys.argv[2]))
