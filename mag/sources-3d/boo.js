import * as T from 'three';
/* Boo, la loupe de Maliboo, en volume : anneau vert, verre, visage qui suit le regard et cligne */
export function boo({lampe=false}={}){
  const g=new T.Group(),vert=new T.MeshPhysicalMaterial({color:0x76E02F,roughness:.32,clearcoat:.8,clearcoatRoughness:.2}),vf=new T.MeshPhysicalMaterial({color:0x3FA512,roughness:.4,clearcoat:.5});
  const an=new T.Mesh(new T.TorusGeometry(1,.21,24,72),vert);g.add(an);
  const bl=new T.Mesh(new T.SphereGeometry(.93,40,28),new T.MeshPhysicalMaterial({color:0xffffff,roughness:.45,clearcoat:1,clearcoatRoughness:.08}));bl.scale.z=.34;g.add(bl);
  const m=new T.Group(),co=new T.Mesh(new T.CylinderGeometry(.13,.16,.42,20),vf),ma=new T.Mesh(new T.CapsuleGeometry(.225,.95,10,24),vert);co.position.y=-1.3;ma.position.y=-2.05;m.add(co,ma);m.rotation.z=-Math.PI/4;g.add(m);
  const v=new T.Group();v.position.z=.3;g.add(v);const no=new T.MeshPhysicalMaterial({color:0x1E0F30,roughness:.18,clearcoat:1}),bc=new T.MeshBasicMaterial({color:0xffffff});
  const y=[-1,1].map(s=>{const o=new T.Group(),e=new T.Mesh(new T.SphereGeometry(.125,24,18),no);e.scale.set(.82,1.28,.5);const r=new T.Mesh(new T.SphereGeometry(.036,10,8),bc);r.position.set(.04,.06,.07);o.add(e,r);o.position.set(.25*s,.13,.02);v.add(o);return o;});
  const cu=new T.QuadraticBezierCurve3(new T.Vector3(-.24,-.17,0),new T.Vector3(0,-.42,.05),new T.Vector3(.24,-.17,0)),bo=new T.Mesh(new T.TubeGeometry(cu,20,.045,10),no);v.add(bo);
  [-1,1].forEach(s=>{const j=new T.Mesh(new T.CircleGeometry(.11,20),new T.MeshBasicMaterial({color:0xFF9DBB,transparent:true,opacity:.55}));j.position.set(.47*s,-.1,-.03);j.rotation.y=.45*s;v.add(j);});
  g.userData={yeux:y,visage:v,manche:m,anneau:an,bl};
  let cl=2;g.maj=(t,rx=0,ry=0)=>{v.position.x=rx*.13;v.position.y=ry*.1;const d=t-cl;const k=d>0&&d<.16?Math.abs(1-d/.08):1;if(d>.16)cl=t+1.8+Math.random()*3.4;y.forEach(o=>o.scale.y=Math.max(.08,k));};
  return g;
}
