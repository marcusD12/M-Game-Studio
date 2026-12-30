"""Six linked conifer meshes with tapered leaders, drooping sprays and two wind bands."""
import bpy as b, numpy as np, random
from math import *
from ranger import D,Z,Mesh,line,path,V
from surfaces import unwrap
def axis(a):return V((cos(a),sin(a),0))
def breeze(ob,seed):
    me=ob.data
    basis=ob.shape_key_add(name='Basis')
    a=np.empty(3*len(me.vertices),'f');basis.data.foreach_get('co',a);a=a.reshape(-1,3)
    x,y,z=a.T
    r=np.hypot(x,y)
    sapling=me.name.startswith('Hazel')
    h=np.maximum(z/max(.1,max(z)),0)
    # Continuous local fields keep co-located trunk, stem and leaf joints together.
    p=seed*1.73
    for i,name in enumerate(['Leader bend','Needle flutter']):
        k=ob.shape_key_add(name=name)
        k.slider_min=-1;k.slider_max=1
        if not i:
            sway=(.096 if sapling else .34)*h**1.8
            d=np.column_stack([sway*cos(p),sway*sin(p),-.012*sway*h])
        else:
            flutter=np.clip((r-(.05 if sapling else .24))*.55,0,1)*np.minimum(1,h*7)
            d=np.column_stack([.052*flutter*np.cos(y*4+z*.5),.041*flutter*np.sin(x*3+y*2),.077*flutter*np.cos(x*2+z+y*1.6)])
        k.data.foreach_set('co',(a+d).astype('f').ravel())
        for f in range(1,243,3):
            t=(f-1)/30
            power=.65+.26*sin(t*1.45+.32*p)
            k.value=power*(.76*sin(t*(1.81+4.1*i)+p*.41)+.23*sin(2.8*t+p+3*i*t))
            k.keyframe_insert('value',frame=f)
    me['wind_profile']='root pin, leader and tip fields'
def conifer(n):
    rng=random.Random(92173+n);u=rng.uniform
    ht=[15.,16.6,18.3,17.4,14.7,18.55][n]
    bottom=[4.1,3.8,3.87,4.54,3.86,3.62][n]
    g=Mesh()
    def trunk(z):
        return V((.024*sin(z*.94+n)*z/9+.027*z*sin(n),.014*z*cos(n)+.046*sin(z*.39),z))
    def rad(z):
        return (.202+.023*cos(n))*max(.025,1-z/ht)**.8+.138*exp(-max(0,z)*3.2)
    prev=None
    for z in [-.24,0,.12,.32,.6]+line(1,ht,36):
        prev=g.loop('bark',[trunk(z)+axis(w)*rad(z)*(1+.061*cos(9*w+z*.6)+.047*cos(5*w+z*.49)) for w in line(0,2*pi,25)[:-1]],prev)
    # Lower dead and torn branches punctuate the otherwise bare trunk.
    for j in range(23):
        z=u(.44,bottom+.1);d=axis(j*2.39+u(-.33,.33))
        p=trunk(z);q=p+d*u(.28,1.14)+Z*u(-.51,.35)
        g.tube('bark',[p,p.lerp(q,.55)+Z*.052,q],u(.009,.032),6)
        if j%2==0:g.tube('bark',[p.lerp(q,.72),q+Z*.15+d*.078],.009,4)
    for j in range(82):
        t=(j+rng.random())/82;z=bottom+(ht-bottom)*t
        d=axis(j*2.398+u(-.41,.41));w=Z.cross(d)
        length=(.31+3.26*(1-t)**.74)*u(.65,1.09)
        fall=length*u(-.02,.37)*(1-t)-.45*t;bow=u(-.3,.3)
        def limb(s):
            return trunk(z)+d*s*length+w*bow*s*s+Z*(.165*sin(pi*s*1.58)-fall*s+.224*s**4)
        g.tube('bark',[limb(a) for a in line(0,1,7)],.007+.005*length,5)
        for k in range(11 if t<.69 else 7):
            a=u(.12,.25)+k*(.74/(11 if t<.69 else 7))
            for side in (-1,1):
                if rng.random()<.13:continue
                origin=limb(a)
                L=min(1.,length*.36)*(.96-.47*a)*u(.63,1.29)
                dest=origin+(d*.53+w*(side*u(.43,.88))-Z*u(-.23,.86))*L
                mid=origin.lerp(dest,.48)+Z*.087
                g.poly('bark',origin+d*.013,origin-d*.013,mid,dest)
                for l in range(1,8):
                    h=l/8
                    o=origin.lerp(dest,h)+Z*(.084*sin(pi*h))
                    sv=Z.cross(dest-origin).normalized()*(-1 if l%2 else 1)
                    tip=o+(sv*u(.13,.41)+d*.154-Z*u(-.087,.64))*L*(1.08-.62*h)
                    # Split each spray into curved, forked needles.
                    tone=rng.choice(['needles','needles','crowns'])
                    m=o.lerp(tip,.46)+Z*.018
                    width=Z.cross(tip-o).normalized()*u(.015,.046)
                    g.poly(tone,o,m-width,tip,m+width)
                    for dr in [-1,1]:
                        q=m.lerp(tip,u(.12,.56))+dr*width*1.63-Z*.038
                        g.poly(tone,o+width*.18*dr,m+width*.68*dr,q)
    return g.data('Fir '+str(n)+' • branch fan',False)
def hazel(n):
    rng=random.Random(345+n);u=rng.uniform;g=Mesh()
    for i in range(6):
        d=axis(i*2.4);p=d*u(.46,1.03)+Z*u(1.05,2.77)
        g.tube('bark',[V((0,0,-.05)),p*.48-d*.19,p],.014,5)
        for j in range(11):
            a=(.28+j*.06);o=p*a-d*(.19*sin(a*pi));v=axis(j*2.4+i)
            tip=o+v*u(.3,.7)+Z*u(.04,.44)
            g.tube('bark',[o,tip],.006,4)
            for k in range(11):
                c=o.lerp(tip,u(.22,1))
                direction=axis(j*2.4+i+u(-2,2))
                w=Z.cross(direction)*u(.021,.052)
                q=c+direction*u(.09,.21)+Z*u(-.134,.034)
                m=c.lerp(q,.5)+Z*.043
                mat=rng.choice(['grasses','crowns','crowns','lichen','bracken' if n==1 else 'grasses'])
                for sign in (-1,1):g.poly(mat,c,m+w*sign-Z*.018,q,m)
    return g.data('Hazel '+str(n),False)
def forest(s):
    rng=random.Random(107);u=rng.uniform
    for n in range(6):
        group=[o for o in s.objects if o.name.startswith('Fir '+str(n)+' LOD 0')]
        tree=conifer(n);unwrap(tree)
        for o in group:o.data=tree
        breeze(group[0],n)
        print(n,len(group),len(tree.vertices),flush=True)
    for n in range(3):
        data=hazel(n);unwrap(data)
        for i in range(19):
            y=u(-2,31);x=path(y)+rng.choice([-1,1])*u(3.43,12.7)
            o=D.objects.new(data.name,data);s.collection.objects.link(o)
            o.location=(x,y,-.021);o.rotation_euler[2]=u(0,2*pi);o.scale*=u(.36,1.14)
        breeze(o,n+11)
    # Use world height and local stem radius to shade mud close to each trunk.
    for o in list(s.objects):
        if o.name.startswith('Icosphere') and o.location.length<24:
            o.scale*=u(.29,.83)
            o.rotation_euler.z=u(0,6.28);o.rotation_euler.y=u(-.33,.33)
    # Add flood debris only on exposed parts of the lane.
    from ranger import trail_height
    H=trail_height();g=Mesh()
    for j in range(2050):
        y=u(-3,19);dx=rng.choice([-1,1])*u(.35,2.31)
        if abs(abs(dx)-.9)<.24:continue
        x=path(y)+dx
        try:z=H(x,y)
        except ValueError:continue
        r=u(.006,.048)*(1 if abs(dx)>1.3 else .61)
        g.cloth(rng.choice(['river stones','mud','bark']),[(z+t*r,x,y,r*w,r*w*.72) for t,w in [(-.42,.84),(.1,1),(.38,.51),(.46,.13)]],.12,1,6)
    a=g.ready('Trail grit');unwrap(a.data)
def share_wind(scene):
    """Keep one evaluated source for each wind rig, even on the CPU path tracer."""
    groups={}
    for o in list(scene.objects):
        if o.type!='MESH' or not o.data.get('wind_profile'):continue
        me=o.data
        if me not in groups:
            c=D.collections.new('Grove • '+me.name)
            proto=D.objects.new('Leader • '+me.name,me)
            c.objects.link(proto)
            groups[me]=c
        anchor=D.objects.new('Stand',None);scene.collection.objects.link(anchor)
        anchor.instance_type='COLLECTION';anchor.instance_collection=groups[me];anchor.matrix_world=o.matrix_world.copy()
        anchor.empty_display_size=.12
        name=o.name
        D.objects.remove(o,do_unlink=True);anchor.name=name
    scene['shared_wind_sources']=len(groups)
