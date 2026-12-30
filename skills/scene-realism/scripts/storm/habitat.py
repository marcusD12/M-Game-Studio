"""Linked understory, leaf fall, animated rain and splash trials."""
import bpy as b, random
from math import *
from ranger import Mesh,V,Z,D,path,foot,trail_height
def woodland(s):
    rng=random.Random(920)
    u=rng.uniform
    def add(data,p):
        ob=D.objects.new(data.name,data);s.collection.objects.link(ob);ob.location=p;return ob
    def axis(q):return V((cos(q),sin(q),0))
    def fern(i):
        g=Mesh()
        for j in range(10):
            a=2*pi*j/10+u(-.23,.23)
            d=axis(a);w=Z.cross(d);size=u(.24,.62);ht=u(.28,.65)
            def along(t):return t*d*size+Z*(ht*(1.9*t-1.28*t*t)-.026)
            m=rng.choice(['crowns','grasses','bracken' if i==3 else 'grasses'])
            g.tube(m,[along(k/10) for k in range(11)],.0024,3)
            for k in range(16):
                t=.18+k*.05;L=(1-t)**.60*.145
                for direction in [-1,1]:
                    o=along(t);tip=o+L*(direction*w*.89+d*.42+Z*u(-.51,.1))
                    mid=o.lerp(tip,.48)+Z*.012
                    g.poly(m,o,mid-d*L*.12,tip,mid+d*L*.16)
        return g.data('Lady fern',False)
    plants=[fern(i) for i in range(4)]
    for o in list(s.objects):
        if o.type!='MESH':continue
        if o.data.name.startswith('Understory'):
            x,y,z=o.location
            factor=(cos(x*2.7+y*.8)+sin(y*2.1-x)+2)/4
            if o.data.name.endswith('005'):
                o.data=rng.choice(plants)
                o.scale*=u(.40,.92)*(.46+factor)
            else:o.scale*=u(.37,1.08)*(.57+.6*factor)
            o.rotation_euler.z=u(0,2*pi)
    # Independent clusters leave breaks in the trail edge.
    for i in range(115):
        y=u(-3,22);x=path(y)+rng.choice([-1,1])*u(1.75,6)
        for k in range(rng.randint(1,4)):
            o=add(rng.choice(plants),(x+u(-.32,.32),y+u(-.35,.35),-.022))
            o.scale=(u(.37,1.02),)*3;o.rotation_euler.z=u(0,6.28)
    g=Mesh()
    for j in range(6800):
        y=u(-4,19);edge=rng.choice([-1,1])
        x=path(y)+edge*(u(.1,2.4) if j%6==0 else u(1.24,5.6))
        if abs(abs(x-path(y))-.87)<.28:continue
        o=V((x,y,.003 if abs(x-path(y))<1.86 else -.021))
        d=axis(u(0,2*pi))*u(.036,.134);w=Z.cross(d)*u(.10,.36)
        mid=o+d*.49+Z*.009;tip=o+d+Z*u(.0,.021)
        m=rng.choice(['bracken','bracken','bark','binding','moss','lichen'])
        for side in (-1,1):g.poly(m,o,mid+w*side-Z*.008,tip,mid)
    add(g.data('Shed leaves',False),(0,0,0))
    # Root flares on the nearest trunks, with a loose skirt of lichen.
    g=Mesh()
    for o in list(s.objects):
        if o.type!='MESH' or not o.data.name.startswith('Fir ') or o.location.length>23:continue
        for j in range(6):
            d=axis(j*pi/3+u(-.36,.36));p=o.location+d*.13
            g.tube('bark',[p+Z*.38,p+d*.16+Z*.08,p+d*u(.45,.87)-Z*.045],.067,7)
            for k in range(6):
                a=p+d*u(.08,.55)+axis(u(0,6))*u(.01,.12)
                h=u(.026,.135)
                g.cloth('lichen',[(a.z+t*h,a.x,a.y,h*v,h*.81*v) for t,v in [(-.55,.97),(.32,1),(.72,.65),(.93,.22)]],.12,1,7)
    add(g.data('Buttress roots'),(0,0,0))
    # Advect a repeating stack of 9 m cells. Wind offsets cancel at wraps.
    D.objects.remove(D.objects['Shutter sample'],do_unlink=True)
    g=Mesh()
    for i in range(4550):
        x,y,z=u(-9,9),u(-5,17),u(0,9)
        for j in (0,1):
            o=V((x-j*.87,y,z+j*9));v=V((.0145,0,-.15))
            r=u(.00075,.0022);side=V((r,0,0))
            g.poly('Rain',o-side,o+side,o+v)
    rain=add(g.data('Rain cell',False),(0,0,0))
    rain.visible_glossy=False;rain.visible_shadow=False;rain.visible_diffuse=False
    for t in range(1,241):
        a=((t-1)%30)/30
        rain.location=(a*.87,(t-1)*.038,-9*a)
        rain.keyframe_insert('location',frame=t)
    for fc in rain.animation_data.action.fcurves:
        for i,k in enumerate(fc.keyframe_points):k.interpolation='CONSTANT' if i%30==29 else 'LINEAR'
    height=trail_height()
    for f in range(16,241,15):
        side=1 if (f-1)%30==0 else -1
        p=foot((f-1)/30,side,height)[0];p.z-=.093
        g=Mesh()
        for j in range(25):
            d=axis(u(0,2*pi));a=d*u(.074,.21)+Z*u(.012,.1)
            g.tube('water',[a,a+Z*.011+d*.009],u(.001,.004),4)
        obj=add(g.data('Heel spray'),p);obj['landing']=f;obj['boot']=side
        for dt,spread,height in [(-1,0,0),(0,.32,.16),(2,.72,1),(4,1,.56),(6,1.2,.03),(7,0,0)]:
            obj.scale=(spread,spread,height);obj.keyframe_insert('scale',frame=f+dt)
