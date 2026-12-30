"""Refine the original Forest-Study.blend benchmark. Run on a copy, never auto-save."""
import bpy,random,math,sys
from mathutils import Vector
from pathlib import Path
from math import sin,cos,pi
def reflections():
    data=bpy.data
    s=bpy.context.scene
    water=data.materials['water'].node_tree.nodes.get('Principled BSDF')
    water.inputs['Metallic'].default_value=0
    water.inputs['IOR'].default_value=1.333
    s.cycles.sample_clamp_direct=2.5
    s.cycles.sample_clamp_indirect=1.0
    s.cycles.blur_glossy=1.0
    s.cycles.samples=48
    rain=data.objects['Shutter sample']
    rain.visible_glossy=False
    rain.visible_shadow=False

def refine():
    data=bpy.data
    meshes=[data.meshes[f'Fir {i} LOD 0'] for i in range(6)]
    if not all(len(m.vertices)==48205 for m in meshes):raise ValueError('Expected original study meshes')
    r=random.Random(743)
    u=r.uniform
    for i,old in enumerate(meshes):
        verts=[];faces=[];slots=[]
        def face(m,*pts):
            faces.append(tuple(range(len(verts),len(verts)+len(pts))))
            verts.extend(pts);slots.append(m)
        z=Vector((0,0,1))
        def axis(a):return Vector((cos(a),sin(a),0))
        def branch(a,b,r0,r1,n=4):
            w=(b-a).normalized();x=w.orthogonal().normalized();y=w.cross(x)
            ring=[x*cos(j*2*pi/n)+y*sin(j*2*pi/n) for j in range(n)]
            for j,h in enumerate(ring):
                t=ring[j-1];face(0,a+t*r0,a+h*r0,b+h*r1,b+t*r1)
        height=15+1.6*i
        branch(-.22*z,height*z,.22,.025,12)
        for j in range(79):
            t=(j+u(0,.7))/79
            base=2.7+.36*i
            stem=z*(base+t*(height-base))
            d=axis(j*2.399+u(-.35,.35));side=z.cross(d)
            length=(1-t)**.58*u(1.7,3.8)
            def point(q):return stem+length*(d*q+z*(q*(.42*t-.12)-.11*sin(q*pi)))
            for k in range(4):branch(point(k/4),point((k+1)/4),.042*(1-k/4),.042*(.76-k/4))
            for k in range(27):
                q=u(.04,1);a=point(q)
                reach=(1-q*.73)*min(1,length)*u(.45,.97)
                b=a+reach*(d*.45+side*((-1)**k)*u(.38,.78)+z*u(-.73,.11))
                branch(a,b,.012,.002,3)
                for l in range(14):
                    p=a.lerp(b,l/14)
                    w=axis(u(0,6.283))
                    e=p+(w*.55+d*.38+z*u(-1.5,.4))*u(.1,.32)*min(1,length)
                    v=z.cross(w)*u(.014,.043)
                    face(1 if r.random()<.78 else 2,p-v,p+v,e)
        m=data.meshes.new(old.name+' fine')
        m.from_pydata(verts,[],faces)
        for s in ['bark','needles','crowns']:m.materials.append(data.materials[s])
        m.polygons.foreach_set('material_index',slots)
        old.user_remap(m)
    return 6
if __name__=='__main__':
    dest=Path(sys.argv[sys.argv.index('--')+1]).resolve()
    if dest.exists():raise FileExistsError(dest)
    refine()
    reflections()
    dest.mkdir(parents=True)
    s=bpy.context.scene
    bpy.ops.wm.save_as_mainfile(filepath=str(dest/'Forest-103.blend'),compress=True)
    s.render.filepath=str(dest/'Forest-103.png')
    bpy.ops.render.render(write_still=True)
