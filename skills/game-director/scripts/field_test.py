"""Synthetic regression fixtures, never hardware evidence."""
from field_review import mechanics,browser
from copy import deepcopy
import math
fixture=dict(frames=240,events=15,active_samples=480,max_pivot_drift_mm=.01,median_contact_gap_mm=.01,peak_contact_gap_mm=.02,minimum_swing_gap_mm=4.,max_tread_penetration_mm=3.,tread_samples=5760,min_forward_knee_mm=54,max_joint_separation_mm=.1,midstance_flexion_deg=[11,17],max_skin_ring_offset_mm=3.,root_excursion_mm=0,upper_tree_excursion_mm=195.,wind_samples=40,packed_images=52,missing=[],mesh_objects=7450,animated_trees=112)
assert mechanics(fixture)[0]=='measured' and mechanics(fixture)[1]['art_review']
n=1
def invalid(func,item):
    global n
    try:func(item)
    except (ValueError,TypeError,KeyError):n+=1
    else:raise AssertionError(item.keys())
for k,v in dict(max_pivot_drift_mm=3,peak_contact_gap_mm=3,root_excursion_mm=4,min_forward_knee_mm=-3,minimum_swing_gap_mm=-1,upper_tree_excursion_mm=0,max_joint_separation_mm=410,max_skin_ring_offset_mm=190,missing=['map.png']).items():
    assert mechanics(dict(fixture,**{k:v}))[0]=='fail'
    n+=1
for k,v in dict(frames=1,events=0,tread_samples=0,active_samples=0,animated_trees=0,packed_images=None,midstance_flexion_deg=[12,10],max_joint_separation_mm=float('nan'),peak_contact_gap_mm=.001).items():
    invalid(mechanics,dict(fixture,**{k:v}))
raw=dict(source_frames=list(range(1,241))*3,submit_ms=[1.]*720,callback_ms=[1000/30]*719,gpu=[])
bench=dict(version='10.5',warmup_seconds=8,measured_seconds=24,width=1280,height=800,mode='Scene reflections',renderer='Synthetic',software=False,raw=raw,callback=dict(count=719,median_ms=1000/30,p95_ms=1000/30,p99_ms=1000/30),frames_visited=240,gpu=None,gpu_status='extension unavailable')
assert browser(bench)[0]=='measured'
assert browser(dict(bench,software=True))[0]=='incomplete'
assert browser(dict(bench,renderer='SwiftShader'))[0]=='incomplete'
n+=3
for k,v in dict(software='no',mode='xyz',renderer='',gpu_status='sampled',width=1400,measured_seconds=2,frames_visited=4,callback=dict(bench['callback'],p95_ms=1.)).items():
    invalid(browser,dict(bench,**{k:v}))
for k,v in dict(submit_ms=[0],source_frames=[0]*720,callback_ms=[0]*719,gpu=[dict(frame=1,ms=3.)]).items():
    invalid(browser,dict(bench,raw=dict(raw,**{k:v})))
gpu=dict(bench,gpu_status='sampled',gpu=dict(count=1,p95_ms=4),raw=dict(raw,gpu=[dict(frame=1,ms=4)]))
assert browser(gpu)[1]['gpu_p95_ms']==4
n+=1
invalid(browser,dict(gpu,gpu_status='disjoint, measurements discarded'))
print(n,'mechanics and browser validation cases passed')
ranger=dict(bench,version='10.6',route='creek-ranger',pose_count=80,frames_visited=80,raw=dict(raw,source_frames=list(range(1,81))*9))
assert browser(ranger)[0]=='measured' and browser(ranger)[1]['source_coverage']==1
assert browser(dict(ranger,renderer='SwiftShader'))[0]=='incomplete'
assert browser(dict(ranger,frames_visited=72,raw=dict(raw,source_frames=list(range(1,73))*10)))[0]=='incomplete'
for k,v in dict(route='other',pose_count=240,version='10.7',raw=raw).items():
    invalid(browser,dict(ranger,**{k:v}))
assert browser(dict(ranger,version='10.5'))[0]=='incomplete'
print('8 Ranger routing checks passed')

# Distinct submission indices in new traces, ordered visit matching in old captures.
def observations(samples):
    return dict(gpu,raw=dict(raw,gpu=samples),gpu=dict(count=len(samples),p95_ms=4))
one=dict(frame=1,ms=4)
indexed=[dict(one,submission=i) for i in [0,240,480]]
for samples in ([one]*3,indexed,indexed[1:]):
    assert browser(observations(samples))[0]=='measured'
for samples in ([one]*4,indexed*2,[indexed[0],one],[dict(one,submission=1)],
                [dict(one,submission=True)],indexed[::-1],[dict(one,submission=720)]):
    invalid(browser,observations(samples))
invalid(browser,dict(bench,raw=dict(raw,submit_ms=[1000]*720)))
invalid(browser,dict(bench,submit=dict(count=720,median_ms=2,p95_ms=1,p99_ms=1)))
assert browser(dict(bench,raw=dict(raw,submit_ms=[33]*719+[100.] )))[0]=='measured'
print('Browser timing integrity and boundary submissions passed')
