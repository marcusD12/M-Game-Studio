"""Regression cases for evidence integrity and reusable-key pathfinding."""
import json, tempfile, unittest
from pathlib import Path
from director import controllers, extra, graph, suite

def check(tool, data, **bounds):
    job = dict(tool=tool, data=data, **bounds)
    with tempfile.TemporaryDirectory() as root:
        path = Path(root) / 'cases.json'
        path.write_text(json.dumps(dict(schema=1, build='test', scenario='edge', checks=[job])), encoding='utf8')
        return next(suite(path))[1]

class Reliability(unittest.TestCase):
    def test_bad_timestamps(self):
        for v in [True, False, None, '0', -1, float('inf'), float('nan')]:
            for data in [dict(sent={'a':v},received=[]),
                         dict(sent={'a':0},received=[dict(id='a',ack_ms=v)]),
                         dict(sent={'a':v},received=[dict(id='a',ack_ms=1)])]:
                with self.subTest(data=data):
                    self.assertEqual(check('network', data, maximums={'unacknowledged_fraction':1}), 'incomplete')
        self.assertEqual(check('network',dict(sent={'a':1}, received=[dict(id='a',ack_ms=0)])), 'incomplete')

    def test_packet_boundaries(self):
        for n in [10,100,1000,10000]:
            lost = 3 if n==10 else n//100
            for missing, result in [(lost-1,'pass'),(lost,'pass'),(lost+1,'fail')]:
                data = dict(sent={str(i):i for i in range(n)},
                            received=[dict(id=str(i),ack_ms=i+4.5) for i in range(n-missing)])
                data['received'].append(dict(id='0',ack_ms=n+1))
                self.assertEqual(check('network',data,maximums={'unacknowledged_fraction':lost/n}),result)
                self.assertEqual(extra('network',data),dict(unacknowledged_fraction=missing/n,duplicate_acks=1,median_rtt_ms=4.5))

    def test_controller_ids(self):
        def join(device,seat):return dict(event='join',device=device,seat=seat)
        for events in [[join(1,0),join('1',1)], [join('pad',0),join(1,'0')],
                       [join('1',0),dict(event='leave',device='1'),join(1,0)]]:
            self.assertEqual(check('controllers',dict(events=events)),'incomplete')
        result = controllers(dict(events=[join(1,0),join('pad',1)]))
        self.assertEqual(json.loads(json.dumps(result))['seats'],{'1':0,'pad':1})
        self.assertEqual(check('controllers',dict(events=[join(1,0),join(1,1)])),'fail')

    def test_key_schema(self):
        for v in ['key',{'k':1},[True],[''],[None],[['k']],None]:
            for key,req in [(v,['k']),(['k'],v)]:
                data = dict(spawns=['a'],goals=['b'],keys={'a':key},edges={'a':[dict(to='b',requires=req)]})
                self.assertEqual(check('graph',data),'incomplete')
        bad = dict(spawns=['a'],goals=['a'],edges={'unused':[dict(to='b',requires='x')]})
        self.assertEqual(check('graph',bad),'incomplete')
        self.assertEqual(check('seeds',dict(maps=[dict(bad,seed=1)])),'incomplete')

    def test_revisit_and_shortest_route(self):
        d = dict(spawns=['a','k'],goals=['b','c'],keys={'k':['red']},
                 edges={'a':[dict(to='b',requires=['red']),dict(to='k'),dict(to='c')],
                        'k':[dict(to='a')]})
        r=graph(d)
        self.assertTrue(r['ok'])
        self.assertEqual(r['routes'][0]['paths'],{'b':['a','k','a','b'],'c':['a','c']})
        self.assertEqual(r['routes'][1]['paths']['b'],['k','a','b'])
        d['keys']={}
        self.assertFalse(graph(d)['ok'])

    def test_stop_after_last_goal_and_preserve_budget(self):
        d=dict(spawns=['0'],goals=['0','1'],edges={str(i):[dict(to=str(i+1))] for i in range(50001)})
        self.assertEqual(graph(d)['routes'][0]['paths'],{'0':['0'],'1':['0','1']})
        d['goals']=['unreachable']
        with self.assertRaisesRegex(ValueError,'state budget'):graph(d)

    def test_exact_fps(self):
        for fps in (24,30,60,90,120,144,240):
            for count in (60,120,240,600,900,1440,3600,7200,36000):
                data=dict(target_fps=fps,frame_ms=[1000/fps]*count)
                self.assertEqual(check('performance_analyzer',data,minimums=dict(mean_fps=fps),maximums=dict(mean_fps=fps)),'pass')
            for delta,side in [(-.000001,'minimums'),(.000001,'maximums')]:
                data=dict(target_fps=fps,frame_ms=[1000/(fps+delta)]*120)
                self.assertEqual(check('performance_analyzer',data,**{side:dict(mean_fps=fps)}),'fail')

    def test_contract(self):
        row=dict(tick=0,states=dict(a={'x':1},b={'x':1}))
        mp=dict(peers=['a','b'],ticks=[row])
        self.assertEqual(check('multiplayer_validator',dict(mp,integer_fields=['x'])),'pass')
        self.assertEqual(check('multiplayer_validator',dict(mp,integer_field=['score'])),'incomplete')
        self.assertEqual(check('multiplayer_validator',dict(mp,integer_fields=['score'])),'incomplete')
        a=dict(tick=-1,event='score',round='a',award='x')
        self.assertEqual(check('trace',dict(events=[a,dict(a,tick=0,award='y')])),'fail')
        g=dict(seed=5,spawns=['a'],goals=['a'],edges={})
        for seed,status in [(5,'incomplete'),('5','incomplete'),(True,'incomplete'),(6,'pass')]:
            self.assertEqual(check('seeds',dict(maps=[g,dict(g,seed=seed)])),status)

if __name__=='__main__':unittest.main()
