'use strict';
// WebGL 2 snippets. Coordinates in metres, Z-up. Use small ripples on trail pools.
const River12={
wave:`
vec3 swell(vec2 xy,vec2 D,float wavelength,float steep,float t){
 float k=6.283185/wavelength;
 float phase=k*dot(xy,D)-sqrt(9.81*k)*t;
 return vec3(D*cos(phase),sin(phase))*(steep/k);
}
vec3 waterOffset(vec2 xy,float t){
 return swell(xy,vec2(.8,.6),.42,.021,t)+swell(xy,vec2(-.6,.8),.24,.018,t);
}
`,
rain:`
if(mode==7){
 float i=float(gl_InstanceID);
 vec3 h=fract(vec3(i*.75487766,i*.56984029,i*.438578)+.234);
 float age=fract(h.z+seconds*1.125);
 float tail=gl_VertexID==0?0.:1.;
 vec2 Q=mod(h.xy*vec2(23.,26.)-observer.xy+vec2(.52*age,0.),vec2(23.,26.));
 pos=vec3(observer.xy+Q-vec2(11.5,2.),8.*(1.-age)-.126*tail);
 pos.x+=tail*.009;
 N=vec3(0,0,1);surface=17;
}
`,
ground:`
if(m==5||m==6){
 for(int j=0;j<12;j++){
  vec3 b=prints[j];float age=seconds-b.z;
  if(age<0.||age>8.)continue;
  vec2 rel=pos.xy-b.xy;
  float r=length(rel);
  if(r>.38)continue;
  if(m==5){
   vec2 shoe=rel*vec2(14.,6.);
   float shape=min(length(shoe-vec2(0.,.26)),length((shoe+vec2(0.,.78))*vec2(1.2,2.1)));
   c*=1.-.45*(1.-smoothstep(.72,.99,shape))*(1.-age/8.)*(.75+.25*cos(rel.y*153.));
  }else if(age<.75)c+=vec3(.09,.13,.14)*(1.-age/.75)*exp(-abs(r-age*.51)*135.);
 }
}
`,
grade:`
 v*=exp2(look.x)*vec3(1.+look.y,.997,1.-look.y);
 v=mix(vec3(dot(v,vec3(.2126,.7152,.0722))),v,look.z);
`
};
