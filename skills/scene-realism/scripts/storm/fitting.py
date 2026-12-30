"""Fit the 10.4 hiker to the triangle surface. Coordinates in meters, +Y forward."""
import bpy as b, math, json, statistics
from math import *
from mathutils import Vector as V, Euler, Matrix, Quaternion
from ranger import D,Z,Mesh,key,line,path,walk,trail_height
from surfaces import unwrap
Y=V((0,1,0)); X=V((1,0,0))
def smooth(x):
    x=min(1,max(0,x))
    return x*x*(3-2*x)
def shape(g,m,z1,z2,r,y=0,x=0):
    g.cloth(m,[(z1,x,y,.92*r,.92*r),(z1+.004,x,y,r,r),(z2-.004,x,y,r,r),(z2,x,y,.93*r,.93*r)],0,1,22)
def cord(g,m,xx,yy,zz,r,a,b):
    g.tube(m,[(xx+a*cos(k),yy,zz+b*sin(k)) for k in line(0,2*pi,26)],r)
def suit():
    g=Mesh()
    def width(t):
        return .177+.052*(1-t)**3+.061*exp(-((t-.856)/.17)**2)-.08*exp(-((t-1.026)/.079)**2)
    g.cloth('oilskin',[(.636*t-.153,0,.033*t,width(t),width(t)*.67)for t in line(0,1,68)],.103,.89,64)
    g.cloth('binding',[(-.16,0,0,.23,.156),(-.149,0,0,.232,.156)],.064,.89)
    g.cloth('rubber',[(.008,0,.01,.198,.136),(.064,0,.01,.189,.132)],.02,.92)
    for s in (-1,1):
        for d in (-1,1):
            g.tube('binding',[(s*width(t)*.83,.033*t+width(t)*.421*d,.636*t-.153)for t in line(0,.84,36)],.003)
        g.tube('pack',[(s*.123,-.134,.148),(s*.184,-.06,.36),(s*.165,.006,.45),(s*.135,.069,.476),(s*.138,.167,.362),(s*.163,.142,.135),(s*.183,.013,.047),(s*.171,-.125,.02)],.026,12)
        g.box('rubber',s*.188,.018,.034,.023,.072,.036)
        g.tube('rubber',[(s*.186,.068,-.09),(s*.163,.096,-.055),(s*.13,.097,-.014)],.006)
    g.tube('binding',[(0,.16,-.15),(0,.134,.042),(0,.158,.24),(0,.193,.38),(0,.154,.47)],.007)
    torso=g.ready('01 | Ochre shell')
    # Gusseted collar with a recessed opening and a brim.
    g.cloth('oilskin',[(.385,0,.01,.15,.145),(.43,0,.016,.166,.163),(.448,0,.005,.176,.158),(.47,0,.01,.166,.17),(.49,0,.017,.17,.169),(.512,0,.023,.155,.157),(.55,0,.026,.13,.143)],.11,.85,60)
    g.cloth('rubber',[(.49,0,.058,.081,.099),(.53,0,.09,.092,.11),(.60,0,.094,.111,.125),(.70,0,.092,.107,.114),(.77,0,.087,.075,.075)],.024)
    rows=[(.474,.035,.149,.158),(.498,.025,.164,.178),(.53,.04,.143,.163),(.555,.049,.142,.165),(.58,.062,.131,.156),(.635,.056,.134,.155),(.695,.063,.133,.154),(.733,.072,.129,.15),(.773,.074,.112,.129),(.808,.077,.081,.097),(.823,.076,.044,.058),(.828,.074,.002,.003)]
    edges=[[],[]];prev=None
    for j,(z,y,w,d) in enumerate(rows):
        limit=[.05,.17,.46,.66,.85,.98,.91,.56,.035,.01,0,0][j]
        ring=[]
        for a in line(limit,2*pi-limit,50):
            k=1+.022*sin(7*a+22*z)+.011*sin(9*a-44*z)+(.043 if j<5 else .009)*sin(2*a+99*z)
            xyz=V((w*k*sin(a),y+k*d*cos(a)+(.054 if j==7 else 0)*max(0,cos(a))**4,z+.003*cos(5*a+24*z)))
            ring.append(len(g.v));g.v.append(xyz)
        for e,i in zip(edges,(0,-1)):e.append(g.v[ring[i]])
        if prev:
            for a in range(49):g.face('oilskin',prev[a],ring[a],ring[a+1],prev[a+1])
        prev=ring
    for s,edge in zip([-1,1],edges):
        g.tube('binding',edge[:9],.006)
        g.tube('binding',[(s*w*.49,y-.877*d,z)for z,y,w,d in rows[1:]],.0022)
    g.tube('rubber',[(-.06,-.116,.602),(0,-.116,.601),(.06,-.116,.602)],.005)
    g.box('buckle',0,-.12,.6,.015,.007,.012)
    hood=g.ready('02 | Storm hood')
    # A tapered pack, strapped top roll, cord lattice and a metal flask.
    g.cloth('pack',[(z,0,y,w,d) for z,y,w,d in [(.016,-.17,.102,.069),(.039,-.191,.157,.112),(.09,-.195,.172,.12),(.23,-.183,.166,.114),(.35,-.181,.153,.102),(.416,-.167,.137,.09),(.434,-.16,.11,.08)]],.057,.51,48)
    g.box('rubber',0,-.198,.056,.163,.119,.039)
    g.box('pack',0,-.292,.176,.141,.064,.102)
    g.box('pack',0,-.211,.363,.172,.115,.057)
    g.box('binding',0,-.326,.34,.156,.009,.019)
    g.tube('rubber',[(-.065,-.151,.41),(-.061,-.151,.47),(.061,-.151,.47),(.065,-.151,.41)],.008)
    for s in [-1,1]:
        x=s*.112
        g.box('rubber',x,-.35,.235,.014,.011,.147)
        g.box('binding',x,-.365,.254,.012,.008,.055)
        g.box('buckle',x,-.373,.301,.02,.008,.024)
        g.box('trim',x,-.382,.306,.009,.003,.004)
        g.box('pack',s*.167,-.181,.146,.039,.079,.084)
        g.box('rubber',s*.168,-.181,.217,.041,.08,.011)
        g.tube('binding',[(s*.085*(-1)**i,-.364,.101+.041*i)for i in range(5)],.0037,6)
        g.tube('rubber',[(s*.14,-.342,.08),(s*.14,-.363,.247),(s*.106,-.353,.28),(s*.008,-.351,.282)],.004)
        for z in (.104,.153,.205,.251):
            g.box('binding',s*.087,-.362,z,.009,.005,.009)
    shape(g,'buckle',.178,.303,.039,-.189,.177);shape(g,'rubber',.30,.329,.024,-.189,.177)
    cord(g,'binding',-.178,-.273,.28,.007,.018,.034)
    g.box('trim',.011,-.339,.342,.047,.005,.008)
    g.tube('denim',[(-.222,-.21,.438),(-.14,-.21,.433),(.085,-.21,.431),(.215,-.211,.438)],.064,28)
    for s in [-1,1]:
        g.tube('binding',[(s*.127,-.21+.068*cos(q),.435+.068*sin(q))for q in line(0,2*pi,36)],.009)
        g.tube('rubber',[(s*.223,-.21+.00315*q*cos(q),.44+.00315*q*sin(q))for q in line(0,6*pi,92)],.003)
    return torso,hood,g.ready('03 | Waxed canvas rucksack')
def boot_mesh(s):
    g=Mesh()
    g.cloth('rubber',[(z,0,y,w,d)for z,y,w,d in [(-.089,.053,.062,.136),(-.081,.053,.068,.146),(-.063,.055,.071,.149),(-.051,.055,.07,.145),(-.026,.061,.066,.136),(-.008,.051,.064,.13),(.017,.018,.059,.084),(.059,.003,.061,.077),(.122,0,.059,.068)]],.023,.72)
    for y in [-.062,-.026,.027,.073,.118,.165]:
        for d in [-1,1]:g.box('rubber',d*.029,y,-.089,.029,.012,.006)
    g.cloth('binding',[(-.043,0,.051,.071,.149),(-.032,0,.051,.071,.143)],0,.74)
    g.box('binding',0,-.073,.071,.013,.006,.045)
    for z in [.075,.1]:g.cloth('binding',[(z,0,0,.065,.073),(z+.01,0,0,.065,.075)])
    for i in range(6):
        z=.098-.022*i;y=.071+max(0,i-2)**2*.008
        for d in [-1,1]:g.tube('binding',[(d*.032,y-.012,z),(0,y+.004,z-.007),(-d*.032,y+.001,z-.014)],.003,5)
    return g.ready('Boot '+str(s))
def limb(s,arm):
    g=Mesh()
    joint=.304 if arm else .436
    mat='oilskin' if arm else 'denim'
    profile=[(-.047,.015),(-.025,.064),(.033,.087),(.129,.078),(.254,.068),(.307,.065),(.361,.067),(.463,.06),(.536,.05),(.565,.052)] if arm else [(-.041,.072),(.044,.094),(.142,.094),(.341,.078),(.436,.076),(.545,.076),(.699,.061),(.774,.058),(.808,.059)]
    def radius(z):
        for (z0,r),(z1,R) in zip(profile,profile[1:]):
            if z<=z1:return r+(R-r)*smooth((z-z0)/(z1-z0))
        return profile[-1][1]
    g.cloth(mat,[(z,0,0,radius(z),radius(z)*1.09) for z in line(profile[0][0],profile[-1][0],60)],.094,.95,32)
    for k in [-1,1]:g.tube('binding' if arm else 'pack',[(k*radius(z),0,z)for z in line(0,profile[-1][0],46)],.0024,4)
    if arm:
        shape(g,'binding',.122,.145,.085)
        shape(g,'rubber',.528,.568,.055);shape(g,'trim',.496,.508,.059)
        g.cloth('rubber',[(.556,0,0,.035,.045),(.598,0,0,.036,.051),(.641,0,0,.034,.052),(.66,0,.008,.03,.046)],.04)
        for i in range(4):
            y=(i-1.5)*.021
            g.tube('rubber',[(0,y,.63),(0,y,.68),(.017*s,y,.70-.005*abs(i-1))],.0115,9)
        g.tube('rubber',[(.017*s,.026,.596),(.026*s,.053,.63),(.033*s,.057,.654)],.017,10)
    else:
        g.box('pack',-s*.087,.006,.249,.018,.069,.085)
        g.box('rubber',-s*.102,.006,.184,.01,.071,.019)
        shape(g,'rubber',.767,.796,.066)
    body=g.ready(('Sleeve ' if arm else 'Thigh ')+str(s))
    body['skin']=True
    body.shape_key_add(name='Basis')
    k=body.shape_key_add(name='Compressed fabric')
    # Front and back bunch differently when elbows or knees flex.
    for p in k.data:
        x,y,z=p.co;d=z-joint;factor=exp(-(d/.093)**2)
        q=(1 if arm else -1)*y/.078
        r=1+factor*(.055+.085*sin(d*183+x*28))*(.62+.38*q)
        p.co=(x*r,y*r,z+.004*factor*sin(x*78+z*46))
    return body,joint
def rigging(scene):
    armature=D.armatures.new('Hiker joints')
    rig=D.objects.new('Walking rig',armature)
    scene.collection.objects.link(rig)
    b.context.view_layer.objects.active=rig;rig.select_set(True)
    pieces={(s,arm):limb(s,arm) for s in (-1,1) for arm in (True,False)}
    b.ops.object.mode_set(mode='EDIT')
    for (s,arm),(ob,j) in pieces.items():
        for i in [0,1]:
            bone=armature.edit_bones.new(ob.name+str(i))
            bone.head=(0,0,i*j);bone.tail=(0,0,(1+i)*j)
    b.ops.object.mode_set(mode='OBJECT')
    for ob,j in pieces.values():
        gr=[ob.vertex_groups.new(name=ob.name+str(i)) for i in (0,1)]
        for p in ob.data.vertices:
            w=smooth(.5+(p.co.z-j)/.138)
            if w<1:gr[0].add([p.index],1-w,'REPLACE')
            if w>0:gr[1].add([p.index],w,'REPLACE')
        mod=ob.modifiers.new('Skin','ARMATURE');mod.object=rig;mod.use_deform_preserve_volume=True
    rig.hide_render=True
    def pose(t,s,arm,P,Q,R,rot):
        ob,j=pieces[s,arm]
        a=(Q-P).normalized();c=(R-Q).normalized()
        k=ob.data.shape_keys.key_blocks[1]
        k.value=smooth(a.angle(c)/1.35);k.keyframe_insert('value',frame=t)
        for i,(pt,direction) in enumerate([(P,a),(Q,c)]):
            pb=rig.pose.bones[ob.name+str(i)]
            axis=rot@Y; y=(axis-axis.project(direction)).normalized()
            q=Matrix((y.cross(direction),y,direction)).transposed().to_quaternion()
            rest=pb.bone.matrix_local
            key(pb,t,rest.inverted()@pt,rest.to_quaternion().inverted()@q@rest.to_quaternion())
    return rig,pieces,pose

def shoe(t,s,h):
    off=.5 if s==-1 else 0
    cycle=t-1+int(30*off);i=cycle%30
    start=1.14*(cycle//30+.30-off)
    def sole(y,pitch):
        yaw=-atan(path(y+.5)-path(y-.5))-.055*s
        p=V((path(y)+.103*s,y,0));horizontal=Euler((0,0,yaw)).to_quaternion()
        heel=p+horizontal@(-.062*Y);toe=p+horizontal@(.165*Y)
        for a in [heel,toe]:a.z=h(a.x,a.y)
        slope=atan2(toe.z-heel.z,.227)
        q=Euler((slope+pitch,0,yaw)).to_quaternion()
        anchor,local=(heel,-.062) if pitch>=0 else (heel+Euler((slope,0,yaw)).to_quaternion()@(Y*.227),.165)
        return anchor-q@V((0,local,-.095)),q
    if i<=18:
        pos,q=sole(start,.18*(1-smooth(i/3))-.385*smooth((i-13)/5))
    else:
        u=(i-18)/12
        pos,q=sole(start,-.385);dest,q1=sole(start+1.14,.18)
        pos=pos.lerp(dest,smooth(u))+Z*(.112*sin(pi*u)**1.45)
        q=q.slerp(q1,smooth((u-.17)/.7))@Quaternion(X,-.143*sin(u*2*pi))
    return pos,q,i
def track(scene):
    for o in list(scene.objects):
        if o.name.startswith(('01 |','02 |','03 |','Sleeve ','Cuff ','Thigh ','Calf ','Boot ')):
            D.objects.remove(o,do_unlink=True)
    h=trail_height();shell,hood,pack=suit()
    boots={s:boot_mesh(s) for s in (-1,1)}
    rig,pieces,pose=rigging(scene)
    bends=[];land={}
    for t in range(1,241):
        step,a,yaw,rot,r=walk(t)
        r.z+=.069
        r.x=path(r.y)+.034*sin(a-.12)
        hipq=rot@Euler((0,.042*sin(a-.35),.115*cos(a-.38))).to_quaternion()
        feet={s:shoe(t,s,h) for s in boots}
        for s,(p,q,i) in feet.items():
            hip=r+hipq@V((s*.092,0,0))
            r.z-=max(0.,(hip-p).length-.865)*1.15
        for ob,lag,tilt,twist in [(shell,0,.148,.115),(hood,.34,.086,.055),(pack,.48,.156,.10)]:
            # +X shoulder goes back when the +X foot reaches forward.
            q=Euler((-tilt+.026*cos(2*a-lag),.046*sin(a-lag),yaw-twist*cos(a-lag-.26)+(.044*sin(step*2.7) if ob==hood else 0))).to_quaternion()
            key(ob,t,r+Z*(.016*(cos(2*a-.5)-cos(2*a-.5-lag))),q)
        for s,(p,q,i) in feet.items():
            hip=r+hipq@V((s*.092,0,0));d=p-hip
            pole=rot@V((s*.084,1,0));pole=(pole-pole.project(d)).normalized()
            offset=sqrt(.436**2-d.length_squared/4)
            knee=hip+d*.5+pole*offset
            bends.append((knee-hip-d/2).dot(rot@Y))
            key(boots[s],t,p,q);pose(t,s,False,hip,knee,p,rot)
            shoulder=r+shell.rotation_quaternion@V((s*.209,.032,.399))
            phase=cos(2*pi*i/30-.28);swing=-.367*phase-.136
            elbow=shoulder+rot@V((s*.153,sin(swing),-cos(swing))).normalized()*.304
            swing+=.448-.138*phase+.118*sin(2*pi*i/30)
            wrist=elbow+rot@V((-.038*s,sin(swing),-cos(swing))).normalized()*.254
            pose(t,s,True,shoulder,elbow,wrist,rot)
            if i==0:land[t]=p+q@V((0,-.062,-.094))
    for ob in scene.objects:
        if 'landing' in ob:ob.location=land[ob['landing']]
    for ob in [shell,hood,pack,rig,*boots.values()]:
        for fc in ob.animation_data.action.fcurves:
            for k in fc.keyframe_points:k.interpolation='LINEAR'
    for ob in [shell,hood,pack,*boots.values(),*[ob for ob,j in pieces.values()]]:
        unwrap(ob.data);ob['hiker']=True
    scene['min_knee_forward_m']=min(bends);scene.frame_set(1)
def report(scene,h):
    err=[];delta=[];prev={};penetration=[];steps=0;air=[]
    for t in range(1,241):
        scene.frame_set(t)
        for s in (-1,1):
            o=D.objects['Boot '+str(s)]
            i=(t-1+(15 if s==-1 else 0))%30
            for y in (-.062,.165):
                active=(i<=13 if y<0 else 3<=i<=18)
                point=o.matrix_world@V((0,y,-.095))
                gap=(point.z-h(*point.xy))*1000
                anchor=s,y
                if active:
                    err.append(abs(gap))
                    if anchor not in prev:prev[anchor]=point
                    delta.append((point-prev[anchor]).length*1000)
                else:prev.pop(anchor,None)
                if i>18:air.append(gap)
            for x in (-.043,.043):
                for y in (-.062,-.026,.027,.073,.118,.165):
                    pt=o.matrix_world@V((x,y,-.095))
                    penetration.append((pt.z-h(*pt.xy))*1000)
            steps+=int(i==0 and t>1)
    scene.frame_set(1)
    return dict(frames=240,events=steps,active_samples=len(err),max_pivot_drift_mm=max(delta),median_contact_gap_mm=statistics.median(err),peak_contact_gap_mm=max(err),minimum_swing_gap_mm=min(air),max_tread_penetration_mm=max(0,-min(penetration)),tread_samples=len(penetration),min_forward_knee_mm=scene.get('min_knee_forward_m',0.)*1000)
