"""Blender 4.3+. Run with --factory-startup in a disposable process."""
import bpy,sys,math
from pathlib import Path
from mathutils import Vector
def surface(name,lo,hi,r0,r1,scale,strength,stretch):
 m=bpy.data.materials.new(name);m.use_nodes=True;m.use_fake_user=True
 n=m.node_tree.nodes; link=m.node_tree.links.new
 def add(t,x,y):
  o=n.new('ShaderNode'+t);o.location=(x,y);return o
 b=n.get('Principled BSDF'); b.location=(340,220);n.get('Material Output').location=(690,210)
 c=add('TexCoord',-1130,0);v=add('VectorMath',-920,0);v.operation='MULTIPLY';v.inputs[1].default_value=stretch;link(c.outputs['Object'],v.inputs[0])
 def noise(x,y,s):
  a=add('TexNoise',x,y);a.inputs['Scale'].default_value=s;a.inputs['Detail'].default_value=5;link(v.outputs[0],a.inputs[0]);return a.outputs['Fac']
 a=noise(-680,270,scale);micro=noise(-680,-130,scale*13)
 for y,colors,k in [(330,[lo,hi],'Base Color'),(20,[(r0,)*3,(r1,)*3],'Roughness')]:
  r=add('ValToRGB',-360,y);link(a,r.inputs[0])
  for i,e in enumerate(r.color_ramp.elements):e.position=.32+i*.36;e.color=(*colors[i],1)
  link(r.outputs[0],b.inputs[k])
 last=None
 for i,h in enumerate([a,micro]):
  bump=add('Bump',-310+i*220,-320);bump.inputs['Strength'].default_value=strength;bump.inputs['Distance'].default_value=.1/(scale*(1 if i==0 else 16));link(h,bump.inputs['Height'])
  if last:link(last,bump.inputs['Normal'])
  last=bump.outputs[0]
 link(last,b.inputs['Normal'])
 return m
def build():
 return [surface('Basalt • rain',(.009,.014,.021),(.18,.21,.23),.08,.67,4,.85,(1,1,1.8)),
 surface('Glacial lake • surface',(.003,.023,.04),(.02,.14,.15),.035,.13,3,.33,(.37,1,2)),
 surface('Wind crust • snow',(.32,.44,.60),(.96,.97,1),.35,.8,6,.48,(1,1,1)),
 surface('Oxidized copper',(.04,.21,.17),(.45,.115,.033),.86,.24,3,.57,(1,1,1.6))]
def preview(path,mats):
 s=bpy.context.scene
 for ob in list(s.objects):bpy.data.objects.remove(ob,do_unlink=True)
 s.render.engine='CYCLES';s.cycles.samples=48;s.cycles.use_denoising=False
 s.render.resolution_x=1200;s.render.resolution_y=342;s.render.resolution_percentage=100
 s.world=bpy.data.worlds.new('Studio');s.world.color=(.055,.065,.09)
 for i,m in enumerate(mats):
  bpy.ops.mesh.primitive_uv_sphere_add(segments=96,ring_count=64,location=((i-1.5)*2.25,0,1))
  ob=bpy.context.object;ob.data.materials.append(m);bpy.ops.object.shade_smooth()
 bpy.ops.mesh.primitive_plane_add(size=200)
 g=bpy.data.materials.new('Floor');g.diffuse_color=(.024,.031,.048,1);bpy.context.object.data.materials.append(g)
 for pos,power,size,col in [((-3,-4,6),780,4,(1,.86,.72)),((2,2,4),950,3,(.62,.8,1)),((5,-3,2),180,2,(1,.95,.9))]:
  bpy.ops.object.light_add(type='AREA',location=pos);o=bpy.context.object;o.data.energy=power;o.data.size=size;o.data.color=col;o.rotation_euler=(Vector((0,0,1))-o.location).to_track_quat('-Z','Y').to_euler()
 bpy.ops.object.camera_add(location=(0,-12,3));s.camera=bpy.context.object;s.camera.data.type='ORTHO';s.camera.data.ortho_scale=9.35;s.camera.rotation_euler=(Vector((0,0,1))-s.camera.location).to_track_quat('-Z','Y').to_euler()
 s.render.filepath=str(path);s.render.image_settings.file_format='PNG';bpy.ops.render.render(write_still=True)
if __name__=='__main__':
 out=Path(sys.argv[sys.argv.index('--')+1]).resolve();out.mkdir(parents=True,exist_ok=False)
 mats=build()
 for i,key,val in [(1,'IOR',1.333),(2,'Subsurface Weight',.065),(3,'Metallic',.58)]:
  mats[i].node_tree.nodes.get('Principled BSDF').inputs[key].default_value=val
 bpy.data.libraries.write(str(out/'Surfaces.blend'),set(mats),fake_user=True)
 preview(out/'Surfaces.png',mats)
