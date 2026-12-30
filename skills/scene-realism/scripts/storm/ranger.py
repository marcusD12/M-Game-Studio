"""Articulated trail walker. Positive Y forward, explicit two-bone knee and stance contacts."""
import bpy as b,math
from math import *
from mathutils import Vector as V, Euler
D=b.data
Z=V((0,0,1))
class Mesh:
    def __init__(self):self.v=[];self.f=[];self.ids=[];self.slots=[]
    def face(self,m,*f):
        if m not in self.slots:self.slots.append(m)
        self.f.append(f);self.ids.append(self.slots.index(m))
    def poly(self,m,*v):
        i=len(self.v);self.v.extend(v);self.face(m,*range(i,i+len(v)))
    def loop(self,m,ring,prev):
        i=len(self.v);self.v.extend(ring);cur=list(range(i,i+len(ring)))
        if prev is None:self.face(m,*reversed(cur))
        else:
            for j in range(len(cur)):self.face(m,prev[j-1],prev[j],cur[j],cur[j-1])
        return cur
    def tube(self,m,points,r,n=7):
        pts=list(map(V,points));prev=None
        d=(pts[1]-pts[0]).normalized();x=d.orthogonal().normalized()
        for j,o in enumerate(pts):
            d=(pts[min(j+1,len(pts)-1)]-pts[max(0,j-1)]).normalized()
            y=d.cross(x).normalized();x=y.cross(d)
            prev=self.loop(m,[o+r*(x*cos(2*pi*i/n)+y*sin(2*pi*i/n)) for i in range(n)],prev)
        self.face(m,*prev)
    def cloth(self,m,rows,wrinkle=0,power=1,n=36):
        prev=None
        for j,(z,x,y,w,d) in enumerate(rows):
            ring=[]
            for k in range(n):
                a=k*2*pi/n
                fold=1+wrinkle*(.45*sin(6*a+z*13)+.32*sin(z*96+3*a+1.6*sin(a*3+z*21))+.23*cos(10*a-z*38))
                def curve(u):return copysign(abs(u)**power,u)
                ring.append((x+w*curve(cos(a))*fold,y+d*curve(sin(a))*fold,z+wrinkle*.037*sin(3*a+z*9)))
            prev=self.loop(m,ring,prev)
        self.face(m,*prev)
    def box(self,m,x,y,z,w,d,h):
        self.cloth(m,[(z+t*h,x,y,w*a,d*a)for t,a in [(-1,.74),(-.83,1),(.83,1),(1,.74)]],0,.36,20)
    def data(self,name,smooth=True):
        me=D.meshes.new(name);me.from_pydata(self.v,[],self.f)
        for k in self.slots:me.materials.append(D.materials[k])
        me.polygons.foreach_set('material_index',self.ids)
        if smooth:me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
        me.update();return me
    def ready(self,name):
        o=D.objects.new(name,self.data(name));b.context.scene.collection.objects.link(o)
        o.rotation_mode='QUATERNION'
        self.__init__();return o
def line(a,b,n):return [a+i*(b-a)/(n-1) for i in range(n)]
def jacket():
    g=Mesh()
    def width(t):
        return .19+.057*(1-t)**3+.061*exp(-((t-.86)/.16)**2)-.078*exp(-((t-1.024)/.085)**2)
    g.cloth('oilskin',[(t*.66-.13,0,t*.064,width(t),width(t)*.67) for t in line(0,1,55)],.085,1,54)
    for s in (-1,1):
        g.tube('binding',[(s*width(t)*.82,t*.064-width(t)*.40,t*.66-.13) for t in line(0,.84,30)],.004)
        g.tube('rubber',[(s*.135,-.15,.22),(s*.224,-.048,.362),(s*.178,.027,.497),(s*.15,.127,.477),(s*.148,.193,.312),(s*.186,.144,.146),(s*.19,-.13,.098)],.025)
        g.box('binding',s*.197,-.038,.086,.013,.043,.039)
    g.cloth('binding',[(-.139,0,0,.244,.16),(-.123,0,0,.25,.164)],.05)
    g.tube('buckle',[(0,.176,.022),(0,.2,.39),(0,.164,.515)],.005)
    torso=g.ready('01 | Ochre shell')
    g.cloth('oilskin',[(.46,0,.052,.145,.16),(.487,0,.033,.162,.178),(.505,0,.019,.167,.172),(.53,0,.026,.148,.165),(.548,0,.018,.155,.16),(.569,0,.029,.134,.156),(.6,0,.048,.128,.145),(.648,0,.078,.135,.16),(.733,0,.098,.139,.161),(.79,0,.117,.127,.144),(.838,0,.131,.101,.117),(.865,0,.137,.064,.073),(.875,0,.138,.016,.02)],.061,1,50)
    for s in [-1,1]:
        g.tube('binding',[(s*.078,-.103,.53),(s*.071,-.084,.595),(s*.074,-.057,.702),(s*.064,-.012,.799),(s*.047,.044,.85),(s*.039,.134,.87)],.003)
    hood=g.ready('02 | Storm hood')
    g.box('pack',0,-.164,.267,.172,.095,.206)
    g.box('rubber',0,-.181,.104,.175,.094,.058)
    g.box('pack',0,-.257,.247,.134,.048,.102)
    g.box('binding',0,-.284,.336,.135,.028,.018)
    g.box('pack',0,-.189,.416,.186,.099,.063)
    g.tube('binding',[(-.064,-.183,.45),(-.055,-.183,.511),(.055,-.183,.511),(.064,-.183,.45)],.009)
    for s in [-1,1]:
        x=s*.112
        g.box('rubber',x,-.303,.276,.016,.009,.155)
        g.box('buckle',x,-.319,.308,.021,.008,.021)
        g.box('binding',x,-.328,.269,.012,.006,.049)
        g.box('binding',x,-.328,.392,.012,.005,.041)
        g.box('pack',s*.176,-.165,.194,.039,.066,.074)
        g.box('rubber',s*.176,-.168,.238,.041,.067,.013)
    g.box('trim',0,-.313,.215,.047,.005,.011)
    g.tube('denim',[(-.228,-.206,.425),(.228,-.206,.425)],.073,24)
    for s in [-1,1]:
        g.tube('binding',[(s*.134,-.206+.076*cos(q),.425+.076*sin(q))for q in line(0,2*pi,32)],.012)
        g.tube('rubber',[(s*.23,-.206+.0033*q*cos(q),.425+.0033*q*sin(q))for q in line(0,6*pi,60)],.004)
    return torso,hood,g.ready('03 | Waxed canvas rucksack')
def limbs(s):
    g=Mesh();parts=[]
    for name,length,top,end,mat in [('Sleeve',.298,.091,.073,'oilskin'),('Cuff',.269,.075,.051,'oilskin'),('Thigh',.435,.101,.078,'denim'),('Calf',.435,.078,.057,'denim')]:
        g.cloth(mat,[(t*length,0,0,r,r*1.058) for t in line(-.12,1.10,34) for r in [(top+(end-top)*t)*(.995-.47*exp(-((t+.14)/.098)**2)-.33*exp(-((t-1.11)/.064)**2))]],.102,.96)
        if name=='Cuff':
            g.cloth('rubber',[(.247,0,0,.057,.061),(.277,0,0,.053,.056),(.319,0,0,.048,.063),(.374,0,0,.03,.044),(.394,0,0,.016,.028)])
            g.cloth('trim',[(.201,0,0,.062,.066),(.217,0,0,.063,.065)])
        if name=='Sleeve':
            g.cloth('binding',[(.131,0,0,.084,.093),(.15,0,0,.085,.092)])
        parts.append(g.ready(name+' '+str(s)))
    g.cloth('rubber',[(-.095,0,.055,.073,.15),(-.064,0,.055,.078,.154),(-.049,0,.057,.076,.15),(-.025,0,.05,.074,.148),(.01,0,.04,.071,.128),(.05,0,.011,.068,.081),(.127,0,0,.068,.075)],.024,.72)
    g.box('binding',0,-.071,.067,.017,.007,.048)
    for z in [.09,.14]:g.cloth('binding',[(z,0,0,.074,.078),(z+.018,0,0,.074,.079)])
    parts.append(g.ready('Boot '+str(s)))
    return parts
def path(y):return 2.3*sin(y*.137)-.315*y*exp(-abs(y)/12)
def key(o,t,p,q):
    o.location=p
    if o.rotation_quaternion.dot(q)<0:q.negate()
    o.rotation_quaternion=q
    o.keyframe_insert('location',frame=t);o.keyframe_insert('rotation_quaternion',frame=t)
def walk(t):
    step=(t-1)/30
    y=step*1.14;angle=2*pi*step
    dx=(path(y+.4)-path(y-.4))/.8
    yaw=-atan(dx)
    rot=Euler((0,0,yaw)).to_quaternion()
    root=V((path(y)+.026*sin(angle),y,.885-.024*cos(2*angle-.5)))
    return step,angle,yaw,rot,root
def trail_height():
    from mathutils.bvhtree import BVHTree
    from functools import lru_cache
    ob=D.objects['Trail'];me=ob.data
    me.calc_loop_triangles()
    tree=BVHTree.FromPolygons([ob.matrix_world@v.co for v in me.vertices],[p.vertices[:] for p in me.loop_triangles],all_triangles=True)
    @lru_cache(maxsize=256)
    def height(x,y):
        hit=tree.ray_cast(V((x,y,1)),V((0,0,-1)),2)[0]
        if hit is None:raise ValueError(('Foot outside measured trail',x,y))
        return hit.z
    return height
def foot(step,s,height):
    off=0 if s==1 else .5
    cycle=step+off;u=cycle%1;start=1.14*(floor(cycle)+.30-off)
    a=max(0,(u-.6)/.4)
    def anchor(y):
        x=path(y)+.103*s
        return V((x,y,height(x,y)+.095))
    p=anchor(start).lerp(anchor(start+1.14),a*a*(3-2*a))+Z*.129*sin(pi*a)**2
    return p,u,a
def dress(scene):
    if 'Fit dummy' in D.objects:
        D.objects.remove(D.objects['Fit dummy'],do_unlink=True)
    else:
        for o in list(scene.objects):
            if o.type=='MESH' and o.animation_data and 'landing' not in o and o.name!='Rain cell':
                if o.name.startswith(('01 |','02 |','03 |','Sleeve ','Cuff ','Thigh ','Calf ','Boot ')):
                    D.objects.remove(o,do_unlink=True)
    height=trail_height()
    torso,hood,pack=jacket()
    pairs={s:limbs(s) for s in (-1,1)}
    cam=scene.camera;cam.rotation_mode='QUATERNION'
    eye0=cam.location.copy();q0=cam.rotation_quaternion.copy()
    for t in range(1,241):
        step,a,yaw,rot,r=walk(t)
        for obj,lag,tilt in [(torso,0,.074),(hood,.37,.017),(pack,.56,.058)]:
            q=Euler((-tilt+.016*cos(2*a-lag),.031*sin(a-lag),yaw+.088*cos(a-lag))).to_quaternion()
            key(obj,t,r+Z*(.024*(cos(2*a-.5)-cos(2*a-.5-lag))),q)
        for s,(upper,fore,thigh,calf,boot) in pairs.items():
            f,u,sw=foot(step,s,height);hip=r+rot@V((s*.106,0,0))
            d=f-hip;pole=rot@V((0,1,0));pole=(pole-pole.project(d)).normalized()
            if d.length>.87001:raise ValueError(('Unreachable stance',t,s,d.length))
            knee=hip+d*.5+pole*sqrt(max(0,.435**2-d.length_squared/4))
            shoulder=r+torso.rotation_quaternion@V((s*.209,.057,.423))
            phase=cos(2*pi*u-.24)
            arm=V((.050*s,-.119*phase-.038,-.27)).normalized()
            elbow=shoulder+rot@arm*.298
            hand=elbow+rot@V((.019*s,-.121*phase+.089,-.252)).normalized()*.269
            for obj,start,end in [(upper,shoulder,elbow),(fore,elbow,hand),(thigh,hip,knee),(calf,knee,f)]:
                key(obj,t,start,(end-start).to_track_quat('Z','Y'))
            # Hold the whole sole level during planted frames.
            key(boot,t,f,Euler((-.36*sin(pi*sw*2)*sin(pi*sw),0,-atan(path(f.y+.5)-path(f.y-.5))-.055*s)).to_quaternion())
        y=r.y
        eye=V((path(y-4.7)-path(-4.7)+.012*sin(a*.5),y-4.7,2.4+.008*sin(2*a)))
        aim=V((path(y+3),y+3,1.3))
        key(cam,t,eye if t>1 else eye0,(aim-eye).to_track_quat('-Z','Y') if t>1 else q0)
    # Force constant interpolation rate between baked samples.
    for o in [torso,hood,pack,*pairs[-1],*pairs[1],cam]:
        for fc in o.animation_data.action.fcurves:
            for k in fc.keyframe_points:k.interpolation='LINEAR'
