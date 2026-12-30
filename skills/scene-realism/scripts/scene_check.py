"""Read-only Blender preflight. Evidence of structure, never a photorealism score."""
import bpy,json,sys
from pathlib import Path
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
def material_report(materials):
    """Trace directly connected shader graphs. Follow external shader inputs on groups. Internal graphs still require review."""
    def trace(socket):
        todo=[ln.from_node for ln in socket.links];seen=set()
        while todo:
            node=todo.pop()
            if node in seen:continue
            seen.add(node)
            if node.type=='GROUP':
                todo.extend(l.from_node for i in node.inputs if i.type=='SHADER' for l in i.links)
            elif node.type!='TEX_IMAGE':
                todo.extend(l.from_node for i in node.inputs for l in i.links)
        return seen
    rows=[]
    for m in sorted(materials,key=lambda v:v.name):
        output=m.node_tree.get_output_node('ALL') if m.use_nodes else None
        graph=trace(output.inputs['Surface']) if output else set()
        shaders=sorted((n for n in graph if n.type=='BSDF_PRINCIPLED'),key=lambda v:v.name)
        if not shaders:rows.append(dict(material=m.name,review=['check shader manually']))
        for shader in shaders:
            row=dict(material=m.name,shader=shader.name,review=[],maps={})
            row['packed']={}
            if any(n.type=='GROUP' for n in graph):row['surface_group']='Inspect internal routing separately'
            for key in ('Base Color','Roughness','Normal'):
                nodes=trace(shader.inputs[key])
                images=sorted({n.image for n in nodes if n.type=='TEX_IMAGE' and n.image},key=lambda v:v.name)
                row['maps'][key]=[[im.name,im.colorspace_settings.name] for im in images]
                row['packed'][key]=[bool(im.packed_file) for im in images]
                if not images:row['review'].append(key+' image unconfirmed')
                if any(n.type=='GROUP' for n in nodes):row['review'].append(key+' group requires inspection')
                if key=='Normal' and images and not any(n.type=='NORMAL_MAP' for n in nodes):
                    row['review'].append('inspect normal decoding')
                for im in images:
                    if (key=='Base Color')==im.colorspace_settings.is_data:
                        row['review'].append(key+' check color space on '+im.name)
            rows.append(row)
    return rows

def camera_path(s,subject):
    """Probe center and near-plane rays at every frame. Report geometry, not alpha."""
    if s!=bpy.context.scene:raise ValueError('active scene required')
    orig=s.frame_current;sub=s.frame_subframe
    previous=None;events=[];tested=0
    try:
        for f in range(s.frame_start,s.frame_end+1):
            s.frame_set(f)
            dg=bpy.context.evaluated_depsgraph_get()
            if not s.camera:raise ValueError('missing camera at '+str(f))
            cam=s.camera.evaluated_get(dg)
            if cam.data.type not in ('PERSP','ORTHO'):raise ValueError('unsupported camera projection')
            mx=cam.matrix_world.normalized();eye=mx.translation.copy()
            corners=[]
            for v in cam.data.view_frame(scene=s):
                if cam.data.type=='PERSP':v*=cam.data.clip_start/abs(v.z)
                else:v.z=-cam.data.clip_start
                corners.append(mx@v)
            center=sum(corners,Vector())/4
            points=[eye,center]+corners+[(corners[j-1]+p)/2 for j,p in enumerate(corners)]
            def cast(a,b):
                d=b-a
                if d.length<1e-7:return None
                hit,loc,n,idx,obj,mat=s.ray_cast(dg,a,d.normalized(),distance=d.length)
                return obj.name if hit else None
            def check(kind,segments):
                for a,b in segments:
                    obstacle=cast(a,b)
                    if obstacle:
                        events.append([f,kind,obstacle]);return
            check('near',[(eye,p) for p in points[1:]]+[(center,p) for p in corners]+[(corners[j-1],p) for j,p in enumerate(corners)])
            if previous:check('crossing',zip(previous,points))
            if subject:
                target=s.objects[subject].evaluated_get(dg)
                p=target.matrix_world.translation
                if target.type=='MESH':p=target.matrix_world@(sum((Vector(c) for c in target.bound_box),Vector())/8)
                uv=world_to_camera_view(s,cam,p)
                if not (0<=uv.x<=1 and 0<=uv.y<=1 and cam.data.clip_start<uv.z<cam.data.clip_end):
                    events.append([f,'outside',subject])
                else:
                    hit=cast(eye,p)
                    if hit and hit!=subject:events.append([f,'sightline',hit])
            tested+=1;previous=points
    finally:s.frame_set(orig,subframe=sub)
    return dict(frames=tested,events=events,subject=subject)

def inspect(s,subject=None,boost=None):
    # Optional evidence for the existing animation review. Subject forward is local +Y.
    flags=[];motion={};settings=dict(resolution_percent=s.render.resolution_percentage)
    if s.render.engine=='CYCLES':
        c=s.cycles
        settings.update(samples=c.samples,bounces=c.max_bounces,diffuse=c.diffuse_bounces,glossy=c.glossy_bounces,denoise=c.use_denoising)
        if c.samples<8:flags.append('Low sample budget. Inspect grain and shimmer.')
        if not c.max_bounces or not c.diffuse_bounces:flags.append('No diffuse bounce. Review indirect lighting and materials.')
    if boost is not None and not subject:raise ValueError('supply the animated object before the boost frame')
    if subject:
        target=s.objects[subject]
        if boost is not None and not s.frame_start+2<=boost<=s.frame_end-2:raise ValueError('boost needs two frames on both sides')
        fps=s.render.fps/s.render.fps_base
        orig=s.frame_current;sub=s.frame_subframe
        try:
            frames={s.frame_start,(s.frame_start+s.frame_end)//2,s.frame_end}
            if boost is not None:frames.add(boost)
            for frame in sorted(frames):
                s.frame_set(frame)
                mat=target.matrix_world.copy()
                fwd=mat.to_quaternion() @ Vector((0,1,0))
                row={}
                for direction,key in ((-1,'before'),(1,'after')):
                    other=frame+direction*2
                    if not s.frame_start<=other<=s.frame_end:continue
                    s.frame_set(other)
                    delta=(target.matrix_world.translation-mat.translation)*direction
                    row[key]=delta.length*fps/2
                    if delta.length>1e-6:row[key+'_angle_deg']=delta.angle(fwd)*57.295779513
                motion[str(frame)]=row
                if max(row.get('before_angle_deg',0),row.get('after_angle_deg',0))>15:
                    flags.append('Check heading, drift or lateral thrust at frame '+str(frame))
                if boost==frame and row['after']<=row['before']*1.01:
                    flags.append('No clear speed gain across declared boost at frame '+str(frame))
        finally:s.frame_set(orig,subframe=sub)

    cam=s.camera;objects=[o for o in s.objects if not o.hide_render]
    meshes=[o for o in objects if o.type=='MESH' and len(o.data.polygons)]
    solids=[o for o in meshes if min(o.dimensions)>1e-5]
    missing=[im.name for im in bpy.data.images if im.source=='FILE' and not im.packed_file and not Path(bpy.path.abspath(im.filepath,library=im.library)).is_file()]
    mats={slot.material for o in objects for slot in o.material_slots if slot.material}
    lights=[o for o in objects if o.type=='LIGHT' and o.data.energy>0]
    issues=[];views=[];start=s.frame_current;subframe=s.frame_subframe
    if not cam:issues.append('missing camera')
    if not solids:issues.append('no mesh with three nonzero dimensions')
    if missing:issues.append('unresolved external images')
    if not mats:issues.append('no assigned materials')
    try:
        if cam:
            for frame in sorted({s.frame_start,(s.frame_start+s.frame_end)//2,s.frame_end}):
                s.frame_set(frame)
                ds=[]
                for o in solids:
                    center=o.matrix_world @ (sum((Vector(c) for c in o.bound_box),Vector())/8)
                    p=world_to_camera_view(s,cam,center)
                    if 0<=p.x<=1 and 0<=p.y<=1 and cam.data.clip_start<p.z<cam.data.clip_end:ds.append(p.z)
                views.append(dict(frame=frame,location=list(cam.matrix_world.translation),centers=len(ds),depth=[min(ds),max(ds)] if ds else None))
                if not ds:issues.append('no in-frame mesh centers at '+str(frame))
    finally:s.frame_set(start,subframe=subframe)
    route=camera_path(s,subject) if cam else None
    if route and route['events']:
        for kind in sorted({e[1] for e in route['events']}):
            frames=[e[0] for e in route['events'] if e[1]==kind]
            issues.append(f'Camera probe {kind} at {len(frames)} frames, first {frames[0]}. Inspect geometry and visibility.')
    maps=material_report(mats)
    if s.get('require_pbr_maps',False) and any(row['review'] for row in maps):
        flags.append('Material maps need review. Inspect material_report and document exceptions.')
    return dict(material_report=maps,camera_path=route,settings=settings,motion=motion,art_review=flags,engine=s.render.engine,meshes=len(meshes),solids=len(solids),materials=len(mats),lights=len(lights),missing_images=missing,views=views,review=issues,scope='Every-frame ray samples plus three framing summaries. May miss interiors and between-ray contacts. Transparency, cuts and rigs require visual review.')
if __name__=='__main__':
    args=sys.argv[sys.argv.index('--')+1:]
    if not 1<=len(args)<=3:raise ValueError('output [subject [boost_frame]]')
    dest=Path(args[0])
    result=inspect(bpy.context.scene,args[1] if len(args)>1 else None,int(args[2]) if len(args)>2 else None)
    with dest.open('x') as out:json.dump(result,out,indent=2)
