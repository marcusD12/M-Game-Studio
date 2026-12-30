"""Art-directed, deterministic environmental signals. One cell per local exposure zone."""
from math import exp, sin, isfinite
import json,sys
def advance(state,controls,dt):
    c=dict(wind=0,opening=0,sun=0,rain=0,exposure=1,immersion=0,dust=0,grass_contact=0,rub=0,disturb=0,slope=0,lamp=0,exhale=0,air_c=18,dew_c=8,glass_c=16,drain=.15)
    if controls.keys()-c.keys():raise ValueError('unknown control')
    c.update(controls)
    if not isfinite(dt) or not 0<dt<=.25:raise ValueError('step in seconds must be positive and <=.25')
    for k,v in c.items():
        low,high=(-80,80) if k.endswith('_c') else (-1 if k=='wind' else 0,1)
        if type(v) not in (int,float) or not low<=v<=high:raise ValueError(k)
    s=dict(state)
    def ease(k,target,rate):
        s[k]=target+(s.get(k,0)-target)*exp(-rate*dt)
    def add(k,v):s[k]=max(0,min(1,s.get(k,0)+v*dt))
    w=c['wind'];r=c['rain']*c['exposure'];flow=w*c['opening']
    ease('curtain',flow,3)
    ease('motes',c['sun']*c['dust']*(1-.8*r),2)
    ease('wet',1 if c['immersion'] else r,6*c['immersion']+2*r+.12+.35*c['sun']+.15*abs(w))
    s['drip']=max(0,s['wet']-.32)*(1-c['immersion'])
    ease('breath',c['exhale']*min(1,max(0,(10-c['air_c'])/10)),6 if c['exhale'] else 2)
    ease('flatten',c['grass_contact'],16 if c['grass_contact'] else .5)
    ease('insects',c['lamp']*(1-r)*(1-.7*abs(w)),1.6)
    ease('fog',max(0,min(1,(c['dew_c']-c['glass_c'])/5)),.9)
    ease('stone_speed',c['disturb']*max(0,c['slope']-.25),7 if c['disturb'] else 3)
    add('stone_distance',s['stone_speed'])
    add('wear',c['rub']*.04)
    old=s.get('pool',0);inflow=.65*r;outflow=c['drain']*old
    s['overflow']=max(0,inflow-outflow-(1-old)/dt)
    add('pool',inflow-outflow)
    add('dirt',.12*c['dust']*(1-s['wet'])-.4*(r+c['immersion']))
    return s
def demo(t):
    return dict(wind=.78*sin(1.8*t)+.18,opening=float(1<t<9),sun=float(t<3 or t>8),rain=float(3<t<7),immersion=float(2<t<3),dust=.8,grass_contact=float(4<t<4.4),rub=.3,disturb=float(4<t<4.3),slope=.8,lamp=float(t<10),air_c=2,dew_c=1,glass_c=-4 if 3<t<8 else 4,exhale=float(t%3<.45))
if __name__=='__main__':
    s={};rows=[]
    for i,c in enumerate(json.load(open(sys.argv[1])) if len(sys.argv)>1 else [demo(i/30) for i in range(360)]):
        s=advance(s,c,1/30);rows.append(s)
    print(json.dumps(rows,allow_nan=False))
