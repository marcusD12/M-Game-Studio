"""Optional, local-only replacement of generated maps by verified CC0 scans."""
from pathlib import Path
import math,json
def entries(manifest,palette):
    root=manifest.resolve().parent
    records=json.loads(manifest.read_text(encoding='utf-8-sig'))
    if type(records)!=dict or not records:raise ValueError('Provide a nonempty object keyed by surface name')
    result={}
    for key,entry in records.items():
        if key not in palette:raise KeyError(key)
        if entry['license']!='CC0' or not entry['source'].startswith('https://') or not entry['credit'].strip():
            raise ValueError('Record the source, credited author and verified CC0 license')
        if entry['normal_space']!='OpenGL':raise ValueError('Use tangent-space normal maps with positive green Y')
        scale=entry['tile_m']
        if type(scale) not in (int,float) or not math.isfinite(scale) or scale<=0:raise ValueError('positive scale in meters required')
        if key in ['mud','moss'] and not 2<=scale<=3:raise ValueError('Use a prepared 2–3 m ground tile')
        paths={}
        for channel in ['base','rough','normal']:
            path=(root/entry[channel]).resolve()
            if not path.is_relative_to(root) or not path.is_file() or path.suffix.lower() not in ['.png','.jpg','.jpeg']:
                raise ValueError('Expected local PNG or JPEG under the manifest directory')
            paths[channel]=path
        if len(set(paths.values()))!=3:raise ValueError('Supply three separate maps')
        result[key]=(entry,paths)
    for k in ('mud','moss'):
        if k in result and result[k][0]['tile_m']!=2.5:
            raise ValueError('Prepare both ground maps at 2.5 meters for the shared trail mask')
    return result

def install(manifest,palette):
    import bpy
    info=entries(manifest,palette)
    for k,(entry,files) in info.items():
        col,rough,_,kind=palette[k]
        palette[k]=(col,rough,entry['tile_m'],kind)
        for channel,path in files.items():
            label=k+' • '+channel
            im=bpy.data.images.load(str(path),check_existing=False)
            w,h=im.size
            if w!=h or w<256 or w>4096 or w&(w-1):raise ValueError('Use square power-of-two maps from 256 to 4096')
            im.colorspace_settings.name='sRGB' if channel=='base' else 'Non-Color'
            im.pack()
            if not im.packed_file:raise ValueError('Image was not packed')
            old=bpy.data.images.get(label)
            if old:
                if old.users>int(old.use_fake_user):raise ValueError('Existing image in use')
                bpy.data.images.remove(old)
            im.name=label
            for field in ('source','license','credit'):im[field]=entry[field]
    return len(info)
