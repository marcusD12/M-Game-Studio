from life import *
def run(s=None,n=90,**c):
    s=s or {}
    for _ in range(n):s=advance(s,c,1/30)
    return s
if __name__=='__main__':
    a=run(wind=-1,opening=1,sun=1,dust=1,lamp=1,grass_contact=1,air_c=-1,exhale=1,disturb=1,slope=.7,rub=1,glass_c=0)
    assert a['curtain']<-.9 and a['motes']>.9 and a['insects']>0 and a['breath']>.9
    assert a['wear']>0 and a['stone_distance']>0 and a['dirt']>0 and a['fog']>.8
    b=run(a);assert b['wear']==a['wear'] and b['flatten']<a['flatten'] and b['fog']<a['fog'] and b['stone_speed']<a['stone_speed']
    assert run(wind=1)['curtain']==0 and run(rain=1,exposure=0)['pool']==0
    wet=run(immersion=1);exitwater=run(wet,1)
    assert exitwater['drip']>0 and run(exitwater,300,sun=1)['drip']==0
    assert run(rain=1)['overflow']>0 and run(a,rain=1)['dirt']==0
    assert run(json.loads(json.dumps(a)))==b
    for v in [{'rain':-1},{'wind':float('nan')},{'rainy':1}]:
        try:run(**v)
        except ValueError:continue
        raise AssertionError(v)
    print('Environment tests passed')
