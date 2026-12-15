// ===== Bộ máy phim 3D "Thỏ Bông Tinh Nghịch" (Three.js r149, biến toàn cục THREE) =====
// Đọc window.TL = {total, title, lines:[{who,start,end,text}], ev:[{k,t,...}]}
// Xuất ra: window.c (canvas tổng hợp), window.draw(t), window.ready, window.TOTAL
(function(){
const TL=window.TL;window.TOTAL=TL.total;const LINES=TL.lines;
const W=1280,H=720,PI=Math.PI;
const clamp=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));
const lerp=(a,b,t)=>a+(b-a)*t;
const seg=(t,a,b)=>b<=a?(t>=b?1:0):clamp((t-a)/(b-a));
const ease=t=>{t=clamp(t);return t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2};
const backOut=t=>{t=clamp(t);const c1=1.9,c3=c1+1;return 1+c3*Math.pow(t-1,3)+c1*Math.pow(t-1,2)};
const angLerp=(a,b,t)=>{let d=((b-a+PI)%(2*PI)+2*PI)%(2*PI)-PI;return a+d*t};
function env(t,a,b,f=.25){if(t<a||t>b)return 0;return Math.min(1,(t-a)/f,(b-t)/f)}
const EV={};for(const e of TL.ev){(EV[e.k]=EV[e.k]||[]).push(e)}for(const k in EV)EV[k].sort((a,b)=>a.t-b.t);
const evs=(k,f)=>(EV[k]||[]).filter(f||(()=>true));
function talk(t,who){for(const l of LINES){if(l.who===who&&t>=l.start&&t<=l.end)return .25+.75*Math.abs(Math.sin((t-l.start)*14)*Math.sin((t-l.start)*5.3+1))}return 0}
function blink(t,per,off){const p=((t+off)%per);return p<.14?Math.sin(p/.14*PI):0}

// ---------- renderer ----------
THREE.ColorManagement.legacyMode=false;
const renderer=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});
renderer.setPixelRatio(1);renderer.setSize(W,H);
renderer.shadowMap.enabled=true;renderer.shadowMap.type=THREE.PCFSoftShadowMap;
renderer.outputEncoding=THREE.sRGBEncoding;renderer.toneMapping=THREE.ACESFilmicToneMapping;renderer.toneMappingExposure=1.0;
const comp=document.createElement('canvas');comp.width=W;comp.height=H;const cx=comp.getContext('2d');window.c=comp;
const scene=new THREE.Scene();
(function(){const g=document.createElement('canvas');g.width=4;g.height=256;const x=g.getContext('2d');const gr=x.createLinearGradient(0,0,0,256);gr.addColorStop(0,'#4fb3ff');gr.addColorStop(.55,'#a9dcff');gr.addColorStop(1,'#e8f7ff');x.fillStyle=gr;x.fillRect(0,0,4,256);const tex=new THREE.CanvasTexture(g);tex.encoding=THREE.sRGBEncoding;scene.background=tex})();
scene.fog=new THREE.Fog(0xcfeeff,24,65);
const camera=new THREE.PerspectiveCamera(32,W/H,.1,200);
scene.add(new THREE.HemisphereLight(0xdff2ff,0x6ab04a,.75));
const sun=new THREE.DirectionalLight(0xfff1d6,1.9);sun.position.set(-6,10,7);sun.castShadow=true;
sun.shadow.mapSize.set(2048,2048);Object.assign(sun.shadow.camera,{left:-10,right:10,top:10,bottom:-10,near:1,far:40});sun.shadow.bias=-.0004;sun.shadow.radius=4;
scene.add(sun);scene.add(sun.target);
const rim=new THREE.DirectionalLight(0xffe0f0,.45);rim.position.set(5,4,-6);scene.add(rim);
const M={};
function mat(hex,rough=.55,extra={}){const k=hex+'_'+rough+JSON.stringify(extra);if(!M[k])M[k]=new THREE.MeshPhysicalMaterial(Object.assign({color:hex,roughness:rough,metalness:0,sheen:.12,sheenColor:new THREE.Color(0xffffff)},extra));return M[k]}
const glossy=c=>mat(c,.08,{clearcoat:1,clearcoatRoughness:.05,sheen:0});
function mesh(geo,m,cast=true){const o=new THREE.Mesh(geo,m);o.castShadow=cast;o.receiveShadow=true;return o}
const S=(r,seg=40)=>new THREE.SphereGeometry(r,seg,Math.round(seg*.75));
const CAP=(r,l)=>new THREE.CapsuleGeometry(r,l,12,24);
const CYL=(a,b,h,s=24)=>new THREE.CylinderGeometry(a,b,h,s);

// ---------- world: đồng cỏ ----------
const ground=mesh(new THREE.CircleGeometry(60,96),mat(0x6cc94a,.95),false);ground.rotation.x=-PI/2;scene.add(ground);
const lawn=mesh(new THREE.CircleGeometry(3,64),mat(0x7fd65a,.95),false);lawn.rotation.x=-PI/2;lawn.position.set(0,.004,.3);lawn.scale.set(2.4,1.3,1);scene.add(lawn);
function hill(x,z,r,c){const h=mesh(S(r,48),mat(c,.95),false);h.scale.set(1,.35,1);h.position.set(x,-r*.05,z);scene.add(h)}
hill(-14,-22,12,0x8fd56c);hill(10,-26,15,0x7cc95a);hill(28,-18,10,0x9ddc7a);hill(-32,-16,10,0x86d064);
function tree(x,z,s=1){const g=new THREE.Group();const tr=mesh(CYL(.16*s,.22*s,1.6*s,16),mat(0x8b5a2b,.8));tr.position.y=.8*s;g.add(tr);
  [[0,2.0,0,.95],[-.55,1.7,.1,.7],[.55,1.75,-.05,.72],[0,1.55,.5,.6]].forEach(([a,b,c,r])=>{const l=mesh(S(r*s,32),mat(0x45b04f,.75));l.position.set(a*s,b*s,c*s);g.add(l)});
  [[.4,2.1,.6],[-.5,1.9,.55],[.1,1.5,.9]].forEach(([a,b,c])=>{const ap=mesh(S(.11*s,16),glossy(0xe8333a));ap.position.set(a*s,b*s,c*s);g.add(ap)});
  g.position.set(x,0,z);scene.add(g);return g}
tree(-5.2,-2.6,1.2);tree(5.6,-3.6,1.3);tree(-9.5,-7,1.4);tree(9.5,-9,1.6);tree(1.5,-10,1.2);
const BUSH={x:4.2,z:-.6};
function bush(x,z,s=1){const g=new THREE.Group();[[0,.38,0,.55],[-.5,.3,.1,.42],[.5,.32,0,.44],[0,.25,.35,.38]].forEach(([a,b,c,r])=>{const o=mesh(S(r,28),mat(0x2f9a3c,.8));o.position.set(a,b,c);g.add(o)});[[-.2,.75,.3],[.3,.6,.45],[-.45,.5,.4]].forEach(([a,b,c])=>{const f=mesh(S(.06,12),mat(0xff7aa8,.5),false);f.position.set(a,b,c);g.add(f)});g.scale.setScalar(s);g.position.set(x,0,z);scene.add(g);return g}
const bigBush=bush(BUSH.x,BUSH.z,1.25);bush(-3.6,-1.6,.9);bush(-7,1.2,1.1);bush(7.4,1,1);
const flowerCols=[0xff7aa8,0xffd84a,0xffffff,0xb48cff,0xff9a3c];
(function(){let s=7;const r=()=>{s=(s*16807)%2147483647;return(s-1)/2147483646};
 for(let i=0;i<110;i++){const a=r()*PI*2,d=3+r()*14,x=Math.cos(a)*d,z=Math.sin(a)*d*.8-1;if(Math.abs(x)<3&&z>-2&&z<4)continue;
  const st=mesh(CYL(.015,.015,.22,6),mat(0x3f9a2c),false);st.position.set(x,.11,z);scene.add(st);
  const fl=mesh(S(.07,12),mat(flowerCols[i%5],.5),false);fl.position.set(x,.24,z);fl.scale.set(1,.6,1);scene.add(fl)}
 for(let i=0;i<200;i++){const x=(r()-.5)*30,z=-r()*12+5;if(Math.abs(x)<2.5&&z>-1.5)continue;const b=mesh(new THREE.ConeGeometry(.025,.16+r()*.1,4),mat(r()<.5?0x3f9a2c:0x8ad86a,.9),false);b.position.set(x,.08,z);scene.add(b)}})();
const clouds=[];
function cloud(x,y,z,s){const g=new THREE.Group();[[0,0,0,1],[1,.25,0,1.2],[2.1,0,0,.95],[1,-.2,.3,1]].forEach(([a,b,c,r])=>{const o=mesh(S(r,24),mat(0xffffff,1),false);o.position.set(a,b,c);g.add(o)});g.scale.setScalar(s);g.position.set(x,y,z);scene.add(g);clouds.push([g,x]);}
cloud(-12,9,-30,1.6);cloud(4,11,-34,2);cloud(16,8.5,-28,1.4);cloud(-24,10,-36,1.8);
const sunBall=mesh(S(2.2,32),new THREE.MeshBasicMaterial({color:0xfff3a0}),false);sunBall.position.set(-16,16,-40);scene.add(sunBall);

// ---------- nhân vật ----------
function eye(g,x,y,z,r){const e=new THREE.Group();const ball=mesh(S(r,32),glossy(0x1d1420));ball.scale.set(.85,1.08,.55);e.add(ball);
  const hl=mesh(S(r*.32,16),new THREE.MeshBasicMaterial({color:0xffffff}),false);hl.position.set(r*.28,r*.38,r*.45);e.add(hl);
  const hl2=mesh(S(r*.14,12),new THREE.MeshBasicMaterial({color:0xffffff}),false);hl2.position.set(-r*.25,-r*.3,r*.48);e.add(hl2);
  e.position.set(x,y,z);g.add(e);return e}
function makeBunny(){
  const W_=0xfbfaff,P=0xffb3c6;const root=new THREE.Group(),body=new THREE.Group();root.add(body);
  const torso=mesh(S(.42),mat(W_,.6));torso.scale.set(1,1.12,.92);torso.position.y=.55;body.add(torso);
  const belly=mesh(S(.3),mat(0xfff0f5,.6));belly.scale.set(1,1.15,.55);belly.position.set(0,.5,.26);body.add(belly);
  const tail=mesh(S(.14),mat(W_,.9));tail.position.set(0,.35,-.38);body.add(tail);
  [-1,1].forEach(s=>{const f=mesh(S(.16),mat(W_,.6));f.scale.set(1,.6,1.5);f.position.set(s*.2,.09,.12);root.add(f)});
  const arms=[-1,1].map(s=>{const p=new THREE.Group();p.position.set(s*.36,.78,.05);const a=mesh(CAP(.085,.22),mat(W_,.6));a.position.y=-.17;p.add(a);const hand=new THREE.Object3D();hand.position.y=-.33;p.add(hand);p.userData.hand=hand;body.add(p);return p});
  const head=new THREE.Group();head.position.y=1.28;body.add(head);
  const hs=mesh(S(.5,48),mat(W_,.55));hs.scale.set(1.06,.94,.98);head.add(hs);
  const eyes=[eye(head,-.2,.05,.41,.135),eye(head,.2,.05,.41,.135)];
  const bow=new THREE.Group();bow.position.set(.3,.42,.12);bow.rotation.z=-.4;[-1,1].forEach(s=>{const lb=mesh(new THREE.ConeGeometry(.11,.2,24),mat(0xff4f8b,.4));lb.rotation.z=s*PI/2;lb.position.x=s*.1;lb.scale.set(1,1,.55);bow.add(lb)});bow.add(mesh(S(.06),mat(0xff2f74,.35)));head.add(bow);
  [-1,1].forEach(s=>{const ck=mesh(S(.09),mat(0xff9ab8,.7),false);ck.scale.set(1,.6,.4);ck.position.set(s*.31,-.13,.37);head.add(ck)});
  const nose=mesh(S(.05),glossy(0xff7aa0));nose.scale.set(1.2,.85,.8);nose.position.set(0,-.07,.48);head.add(nose);
  const mouth=mesh(S(.07),mat(0x8a2340,.6),false);mouth.position.set(0,-.2,.43);mouth.scale.set(1,.15,.5);head.add(mouth);
  const teeth=mesh(new THREE.BoxGeometry(.07,.06,.02),mat(0xffffff,.3),false);teeth.position.set(0,-.205,.46);head.add(teeth);
  const ears=[-1,1].map(s=>{const p=new THREE.Group();p.position.set(s*.17,.38,-.02);const e=mesh(CAP(.11,.55),mat(W_,.6));e.position.y=.36;e.scale.set(1,1,.6);p.add(e);
    const inn=mesh(CAP(.06,.45),mat(P,.7),false);inn.position.set(0,.36,.05);inn.scale.set(1,1,.4);p.add(inn);head.add(p);return p});
  return {kind:'bunny',root,body,head,eyes,mouth,teeth,ears,arms,headY:1.55,height:2.1};
}
function makeBear(){
  const B=0xa86b3c,L=0xf1cc9a,D=0x6e3f1d;const root=new THREE.Group(),body=new THREE.Group();root.add(body);
  const fur={sheen:.6,sheenColor:new THREE.Color(0xffd2a0)};
  const torso=mesh(S(.6),mat(B,.85,fur));torso.scale.set(1,1.05,.92);torso.position.y=.72;body.add(torso);
  const belly=mesh(S(.42),mat(L,.85));belly.scale.set(1,1.1,.5);belly.position.set(0,.66,.38);body.add(belly);
  const legs=[-1,1].map(s=>{const p=new THREE.Group();p.position.set(s*.28,.32,0);const l=mesh(CAP(.17,.12),mat(B,.85));l.position.y=-.14;p.add(l);const pad=mesh(S(.2),mat(B,.85));pad.scale.set(1,.55,1.3);pad.position.set(0,-.28,.06);p.add(pad);root.add(p);return p});
  const arms=[-1,1].map(s=>{const p=new THREE.Group();p.position.set(s*.55,1.0,.05);const a=mesh(CAP(.14,.3),mat(B,.85));a.position.y=-.24;p.add(a);const hand=new THREE.Object3D();hand.position.y=-.48;p.add(hand);p.userData.hand=hand;body.add(p);return p});
  const head=new THREE.Group();head.position.y=1.62;body.add(head);
  const hs=mesh(S(.56,48),mat(B,.85,fur));hs.scale.set(1.08,.95,.98);head.add(hs);
  [-1,1].forEach(s=>{const e=mesh(S(.19),mat(B,.85));e.position.set(s*.42,.42,-.05);e.scale.set(1,1,.6);head.add(e);const ei=mesh(S(.11),mat(D,.9),false);ei.position.set(s*.42,.42,.04);ei.scale.set(1,1,.4);head.add(ei)});
  const snout=mesh(S(.24),mat(L,.8));snout.scale.set(1.15,.8,.8);snout.position.set(0,-.14,.44);head.add(snout);
  const nose=mesh(S(.08),glossy(0x2a1a12));nose.scale.set(1.3,.85,.8);nose.position.set(0,-.06,.63);head.add(nose);
  const eyes=[eye(head,-.22,.11,.47,.11),eye(head,.22,.11,.47,.11)];
  const brows=[-1,1].map(s=>{const b=mesh(CAP(.025,.12),mat(D,.9),false);b.rotation.z=PI/2;b.position.set(s*.22,.31,.5);head.add(b);return b});
  [-1,1].forEach(s=>{const ck=mesh(S(.08),mat(0xff9a8a,.8),false);ck.scale.set(1,.6,.4);ck.position.set(s*.38,-.08,.42);head.add(ck)});
  const mouth=mesh(S(.08),mat(0x6a1a1a,.6),false);mouth.position.set(0,-.3,.58);mouth.scale.set(1,.15,.5);head.add(mouth);
  return {kind:'bear',root,body,head,eyes,mouth,brows,arms,legs,headY:1.95,height:2.4};
}
const CH={bunny:makeBunny(),bear:makeBear()};for(const k in CH)scene.add(CH[k].root);

// ---------- đạo cụ ----------
const P={};
function balloon(col){const g=new THREE.Group();const b=mesh(S(.26,32),glossy(col));b.scale.set(1,1.18,1);b.position.y=1.75;g.add(b);const k=mesh(new THREE.ConeGeometry(.05,.08,12),mat(col,.3));k.position.y=1.43;k.rotation.x=PI;g.add(k);
  const str=mesh(CYL(.006,.006,1.43,6),mat(0xffffff,.6),false);str.position.y=.715;g.add(str);g.userData.ball=b;return g}
const BCOL={do:0xe8333a,vang:0xffc928,xanhduong:0x2f7bff,xanhla:0x3cc45a,hong:0xff6fb0,tim:0x9a5cff,cam:0xff8a2a};
for(const [k,c] of Object.entries(BCOL)){P['bong_'+k]=balloon(c)}
P.qua=(function(){const g=new THREE.Group();const b=mesh(new THREE.BoxGeometry(.5,.42,.5),mat(0x4fb3ff,.4));b.position.y=.21;g.add(b);const r1=mesh(new THREE.BoxGeometry(.52,.44,.09),mat(0xff4f8b,.35));r1.position.y=.21;g.add(r1);const r2=mesh(new THREE.BoxGeometry(.09,.44,.52),mat(0xff4f8b,.35));r2.position.y=.21;g.add(r2);
  [-1,1].forEach(s=>{const l=mesh(S(.1,16),mat(0xff4f8b,.35));l.scale.set(1.3,.6,.6);l.position.set(s*.1,.46,0);l.rotation.z=s*.5;g.add(l)});return g})();
P.ban=(function(){const g=new THREE.Group();const top=mesh(CYL(.85,.85,.08,40),mat(0xffffff,.5));top.position.y=.62;g.add(top);const cl=mesh(CYL(.9,.9,.03,40),mat(0xff9ab8,.6));cl.position.y=.6;g.add(cl);const leg=mesh(CYL(.08,.12,.6,16),mat(0xd9a05b,.6));leg.position.y=.3;g.add(leg);const ft=mesh(CYL(.4,.4,.05,24),mat(0xd9a05b,.6));ft.position.y=.03;g.add(ft);return g})();
P.banh=(function(){const g=new THREE.Group();const l1=mesh(CYL(.42,.42,.24,40),mat(0xfff3e0,.5));l1.position.y=.12;g.add(l1);const ic=mesh(CYL(.43,.43,.05,40),mat(0xff8fb8,.35));ic.position.y=.24;g.add(ic);
  const l2=mesh(CYL(.3,.3,.2,40),mat(0xfff3e0,.5));l2.position.y=.36;g.add(l2);const ic2=mesh(CYL(.31,.31,.05,40),mat(0xff8fb8,.35));ic2.position.y=.46;g.add(ic2);
  const st=mesh(S(.07,16),glossy(0xe8333a));st.position.y=.53;g.add(st);
  for(let i=0;i<10;i++){const a=i/10*PI*2;const d=mesh(S(.035,10),mat(0xffffff,.4),false);d.position.set(Math.cos(a)*.42,.26,Math.sin(a)*.42);g.add(d)}
  const candles=[],flames=[];for(let i=0;i<5;i++){const a=i/5*PI*2+.3;const cd=mesh(CYL(.022,.022,.16,10),mat([0x4fb3ff,0xffc928,0x3cc45a,0xff6fb0,0x9a5cff][i],.4),false);cd.position.set(Math.cos(a)*.2,.56,Math.sin(a)*.2);g.add(cd);candles.push(cd);
    const fl=mesh(new THREE.ConeGeometry(.03,.08,10),new THREE.MeshBasicMaterial({color:0xffb52e}),false);fl.position.set(Math.cos(a)*.2,.68,Math.sin(a)*.2);g.add(fl);flames.push(fl)}
  g.userData={candles,flames};return g})();
P.mat_ong=(function(){const g=new THREE.Group();const pot=mesh(S(.22,24),mat(0xd98c2a,.5));pot.scale.set(1,.9,1);pot.position.y=.2;g.add(pot);const lid=mesh(CYL(.16,.18,.06,24),mat(0xb8701c,.5));lid.position.y=.38;g.add(lid);const hn=mesh(CYL(.2,.21,.05,24),mat(0xffc928,.2));hn.position.y=.33;g.add(hn);return g})();
P.co=(function(){const g=new THREE.Group();const cols=[0xe8333a,0xffc928,0x2f7bff,0x3cc45a,0xff6fb0,0x9a5cff];[-1.6,1.6].forEach(x=>{const p=mesh(CYL(.04,.04,2.2,10),mat(0xd9a05b,.6));p.position.set(x,1.1,0);g.add(p)});
  for(let i=0;i<11;i++){const x=-1.45+i*.29,y=2.05-Math.sin(i/10*PI)*.35;const f=mesh(new THREE.ConeGeometry(.12,.26,3),mat(cols[i%6],.5));f.position.set(x,y-.13,0);f.rotation.x=PI;f.rotation.y=PI/6;g.add(f)}return g})();
P.keo=(function(){const g=new THREE.Group();const b=mesh(S(.08,16),glossy(0xff4f8b));b.scale.set(1.3,1,1);g.add(b);[-1,1].forEach(s=>{const w=mesh(new THREE.ConeGeometry(.06,.1,12),mat(0xff9ab8,.4));w.rotation.z=s*PI/2;w.position.x=s*.13;g.add(w)});return g})();
for(const k in P){P[k].visible=false;scene.add(P[k])}
// trạng thái đạo cụ theo sự kiện: show/hide/move/attach/detach/fly/pop
const PROPEV=evs('prop');
const _v=new THREE.Vector3();
function propState(id,t){let st={vis:false,x:0,y:0,z:0,sc:1,att:null,fly:null,pop:null};let prev=null;
  for(const e of PROPEV){if(e.id!==id||e.t>t)continue;
    if(e.a==='show'){st={vis:true,x:e.x||0,y:e.y||0,z:e.z||0,sc:e.s||1,att:null,fly:null,pop:null,showT:e.t}}
    else if(e.a==='hide'){st.vis=false}
    else if(e.a==='move'){const q=ease(seg(t,e.t,e.t+(e.d||1)));st.x=lerp(st.x,e.x,q);st.y=lerp(st.y,e.y??st.y,q);st.z=lerp(st.z,e.z,q)}
    else if(e.a==='attach'){st.att={who:e.who,hand:e.hand||1,dx:e.dx||0,dy:e.dy||0,since:e.t};st.vis=true}
    else if(e.a==='detach'){st.att=null;st.x=e.x;st.y=e.y||0;st.z=e.z;}
    else if(e.a==='fly'){st.fly={t:e.t,d:e.d||4};}
    else if(e.a==='pop'){st.pop={t:e.t}}}
  return st}

// ---------- tư thế nhân vật ----------
const POS=evs('pos'),FACE=evs('face'),ANIM=evs('anim');
function posAt(who,t){let x=0,z=0,y=0,mv=null,last=null;for(const e of POS){if(e.who!==who)continue;if(e.t>t)break;
  if(e.a==='place'){x=e.x;z=e.z;y=e.y||0;last=null;continue}const d=e.d||1;if(t>=e.t+d){if(Math.hypot(e.x-x,e.z-z)>.05)last={end:e.t+d,yaw:Math.atan2(e.x-x,e.z-z)};x=e.x;z=e.z;y=e.y??y}else{const q=ease(seg(t,e.t,e.t+d));mv={fx:x,fz:z,tx:e.x,tz:e.z,q,dur:d};x=lerp(x,e.x,q);z=lerp(z,e.z,q);if(e.y!=null)y=lerp(y,e.y,q)}}
  return {x,y,z,mv,last}}
function faceTarget(who,t,pos,other){let tg='auto',ft=-9,prev='auto';for(const e of FACE){if(e.who!==who)continue;if(e.t>t)break;prev=tg;tg=e.f;ft=e.t}
  const val=f=>{if(typeof f==='number')return f;if(f==='cam')return 0;if(f==='back')return PI;if(f==='left')return -PI/2;if(f==='right')return PI/2;
    const dx=other.x-pos.x,dz=other.z-pos.z,a=Math.atan2(dx,dz);if(f==='other')return clamp(((a+PI)%(2*PI)+2*PI)%(2*PI)-PI,-1.15,1.15);return angLerp(0,a,.32)};
  return angLerp(val(prev),val(tg),ease(seg(t,ft,ft+.4)))}
function animsAt(who,t){const r={};for(const e of ANIM){if(e.who!==who&&e.who!=='both')continue;if(e.t>t)break;const w=env(t,e.t,e.t+e.d,Math.min(.3,e.d/3));if(w>0)r[e.a]=Math.max(r[e.a]||0,w),r[e.a+'_t']=t-e.t}return r}
const yawMem={};
function poseChar(name,t){const C=CH[name],other=name==='bunny'?'bear':'bunny';const p=posAt(name,t),po=posAt(other,t);
  const A=animsAt(name,t);let yaw=faceTarget(name,t,p,po);
  let hop=0,walkPh=0,moving=false;
  if(p.mv&&Math.hypot(p.mv.tx-p.mv.fx,p.mv.tz-p.mv.fz)>.05){moving=true;yaw=Math.atan2(p.mv.tx-p.mv.fx,p.mv.tz-p.mv.fz);walkPh=t*(name==='bunny'?2.4:1.8)}
  if(!moving&&p.last&&t-p.last.end<.5){yaw=angLerp(p.last.yaw,yaw,ease((t-p.last.end)/.5))}
  const isB=name==='bunny';
  // reset
  C.root.position.set(p.x,p.y,p.z);C.body.position.set(0,0,0);C.body.rotation.set(0,0,0);C.body.scale.set(1,1,1);C.head.rotation.set(0,0,0);
  C.arms[0].rotation.set(0,0,-.25*(isB?1:.6));C.arms[1].rotation.set(0,0,.25*(isB?1:.6));
  let eyeS=1,mouthO=0,squint=0;
  // di chuyển
  if(moving){if(isB){hop=Math.abs(Math.sin(walkPh*PI));C.root.position.y+=hop*.5;C.arms[0].rotation.z-=hop*.4;C.arms[1].rotation.z+=hop*.4}
    else{const s=Math.sin(walkPh*PI);C.root.position.y+=Math.abs(s)*.08;C.legs[0].rotation.x=s*.6;C.legs[1].rotation.x=-s*.6;C.body.rotation.z=s*.06;C.arms[0].rotation.x=s*.4;C.arms[1].rotation.x=-s*.4}}
  else if(!isB){C.legs[0].rotation.x=0;C.legs[1].rotation.x=0}
  // thở / lắc nhẹ
  C.body.rotation.z+=Math.sin(t*1.5+(isB?0:1))*.025;C.head.rotation.z=Math.sin(t*1.2+(isB?.5:2))*.05;C.head.rotation.x=Math.sin(t*1.9)*.035;
  // hành động
  const w=k=>A[k]||0,tt=k=>A[k+'_t']||0;
  if(w('wave')){const k=w('wave');C.arms[1].rotation.z=lerp(C.arms[1].rotation.z,2.5+Math.sin(tt('wave')*13)*.35,k);C.head.rotation.z+=k*.08}
  if(w('dance')){const k=w('dance'),q=tt('dance');C.root.position.y+=k*Math.abs(Math.sin(q*PI*2))*(isB?.4:.15);C.body.rotation.z+=k*Math.sin(q*PI*2)*.18;yaw+=k*Math.sin(q*PI)*.5;
    C.arms[0].rotation.z=lerp(C.arms[0].rotation.z,-2.2-Math.sin(q*8)*.5,k);C.arms[1].rotation.z=lerp(C.arms[1].rotation.z,2.2+Math.sin(q*8)*.5,k);squint=Math.max(squint,k*.6)}
  if(w('jump')){const k=w('jump'),q=tt('jump');const j=Math.abs(Math.sin(q*PI*1.4));C.root.position.y+=k*j*(isB?.9:.45);C.arms[0].rotation.z=lerp(C.arms[0].rotation.z,-2.6,k*j);C.arms[1].rotation.z=lerp(C.arms[1].rotation.z,2.6,k*j);squint=Math.max(squint,k*.7)}
  if(w('happy')){const k=w('happy'),q=tt('happy');C.root.position.y+=k*Math.abs(Math.sin(q*PI*2.2))*(isB?.15:.06);C.arms[0].rotation.z-=k*.6;C.arms[1].rotation.z+=k*.6;squint=Math.max(squint,k*.55)}
  if(w('sad')){const k=w('sad');C.head.rotation.x+=k*.35;C.body.rotation.x=k*.12;C.arms[0].rotation.z=lerp(C.arms[0].rotation.z,-.05,k);C.arms[1].rotation.z=lerp(C.arms[1].rotation.z,.05,k);eyeS=lerp(eyeS,.8,k);if(isB)C.ears.forEach((e,i)=>e.userData.droop=k)}
  if(w('think')){const k=w('think');C.arms[1].rotation.set(lerp(0,-1.2,k),0,lerp(C.arms[1].rotation.z,.9,k));C.head.rotation.z+=k*.22;C.head.rotation.x-=k*.12;}
  if(w('surprise')){const k=w('surprise'),q=tt('surprise');C.root.position.y+=k*Math.max(0,Math.sin(Math.min(q,.5)*PI*2))*.25;C.arms[0].rotation.z=lerp(C.arms[0].rotation.z,-1.5,k);C.arms[1].rotation.z=lerp(C.arms[1].rotation.z,1.5,k);eyeS=lerp(eyeS,1.3,k);mouthO=Math.max(mouthO,k*.8)}
  if(w('clap')){const k=w('clap'),q=tt('clap');const c=Math.abs(Math.sin(q*PI*3));C.arms[0].rotation.set(-1.3*k,0,lerp(C.arms[0].rotation.z,-.2-c*.5,k));C.arms[1].rotation.set(-1.3*k,0,lerp(C.arms[1].rotation.z,.2+c*.5,k));squint=Math.max(squint,k*.5)}
  if(w('laugh')){const k=w('laugh'),q=tt('laugh');C.body.rotation.z+=k*Math.sin(q*30)*.05;C.root.position.y+=k*Math.abs(Math.sin(q*12))*.04;squint=Math.max(squint,k);mouthO=Math.max(mouthO,k*(.5+.4*Math.abs(Math.sin(q*12))))}
  if(w('point')){const k=w('point');C.arms[1].rotation.set(-1.4*k,0,lerp(C.arms[1].rotation.z,.3,k))}
  if(w('shy')){const k=w('shy');C.head.rotation.x+=k*.25;C.head.rotation.z+=k*.15;C.arms[0].rotation.set(-.7*k,0,lerp(C.arms[0].rotation.z,.3,k));C.arms[1].rotation.set(-.7*k,0,lerp(C.arms[1].rotation.z,-.3,k));squint=Math.max(squint,k*.4)}
  if(w('hold')){const k=w('hold');C.arms[1].rotation.set(-.5*k,0,lerp(C.arms[1].rotation.z,1.2,k))}
  if(w('hold2')){const k=w('hold2');C.arms[0].rotation.set(-1.0*k,0,lerp(C.arms[0].rotation.z,-.4,k));C.arms[1].rotation.set(-1.0*k,0,lerp(C.arms[1].rotation.z,.4,k))}
  if(w('eat')){const k=w('eat'),q=tt('eat');C.arms[1].rotation.set(-1.6*k,0,lerp(C.arms[1].rotation.z,.6,k));mouthO=Math.max(mouthO,k*Math.abs(Math.sin(q*9))*.7);squint=Math.max(squint,k*.4)}
  if(w('blow')){const k=w('blow');C.head.rotation.x-=k*-.15;mouthO=Math.max(mouthO,k*.35);C.body.rotation.x=k*.1}
  if(w('sneak')){const k=w('sneak');C.body.scale.y=1-.12*k;C.body.rotation.x=.18*k;C.root.position.y-=.05*k;C.arms[0].rotation.set(-.6*k,0,C.arms[0].rotation.z);C.arms[1].rotation.set(-.6*k,0,C.arms[1].rotation.z)}
  if(w('float')){const k=w('float'),q=tt('float');C.root.position.y+=k*Math.min(1,q/1.5)*(2.0+Math.sin(q*2.5)*.3);C.body.rotation.z+=k*Math.sin(q*3)*.2;C.arms[1].rotation.z=lerp(C.arms[1].rotation.z,2.8,k);C.arms[0].rotation.z=lerp(C.arms[0].rotation.z,-1.5+Math.sin(q*9)*.6,k);mouthO=Math.max(mouthO,k*.5);eyeS=lerp(eyeS,1.25,k)}
  if(w('sleep')){const k=w('sleep');C.head.rotation.x+=k*.3;squint=Math.max(squint,k);C.body.scale.y*=1+Math.sin(t*2)*.02*k}
  if(w('nod')){const k=w('nod'),q=tt('nod');C.head.rotation.x+=k*Math.sin(q*9)*.18}
  if(w('shake')){const k=w('shake'),q=tt('shake');C.head.rotation.y=k*Math.sin(q*10)*.35}
  if(w('cry')){const k=w('cry'),q=tt('cry');C.head.rotation.x+=k*.15;squint=Math.max(squint,k);C.body.rotation.z+=k*Math.sin(q*14)*.03}
  if(w('sit')){const k=w('sit');C.root.position.y-=k*(isB?.18:.3);if(!isB){C.legs.forEach(l=>{l.rotation.x=-1.3*k})}}
  // xoay mặt mượt
  C.root.rotation.y=yaw;
  // squash khi nhảy
  if(isB&&moving){const sq=1-(1-hop)*.12;C.body.scale.set(1/Math.sqrt(sq),sq*C.body.scale.y,1/Math.sqrt(sq))}
  // tai thỏ
  if(isB){const vy=hop*Math.cos(walkPh*PI);C.ears.forEach((e,i)=>{const s=i?1:-1;const dr=w('sad');e.rotation.z=s*(-.12-hop*.25-dr*.9)+Math.sin(t*3+i)*.05;e.rotation.x=-.15+vy*.25+dr*.3})}
  // mặt
  const m=Math.max(talk(t,name),mouthO);C.mouth.scale.set(1,.15+m*.75,.5);if(C.teeth)C.teeth.visible=m<.3;
  const b=Math.max(blink(t,isB?3.3:4.1,isB?.4:1.7),squint);C.eyes.forEach(e=>e.scale.set(eyeS,eyeS*(1-b*.88),eyeS));
  if(C.brows)C.brows.forEach((br,i)=>{br.position.y=.31+(m>.1?.03:0)+(w('surprise')*.06)-(w('sad')*.02);br.rotation.z=PI/2+(i?-1:1)*(w('sad')*.35-w('think')*.2)});
}

// ---------- máy quay ----------
const CAMEV=evs('cam');
function shotPose(sh,t){const b=posAt('bunny',t),r=posAt('bear',t);const on=sh.on||'both';
  const sep0=Math.hypot(b.x-r.x,b.z-r.z);const on2=(on==='both'&&sep0>7)?'bunny':on;
  const tgt=on2==='bunny'?b:on2==='bear'?r:{x:(b.x+r.x)/2,z:(b.z+r.z)/2,y:0};
  const hy=on2==='bunny'?1.45:on2==='bear'?1.75:1.35;const side=sh.side||0;
  let pos,look;
  switch(sh.shot){
    case 'wide':pos=[tgt.x+side*2,3.0,tgt.z+12.5];look=[tgt.x,1.2,tgt.z];break;
    case 'two':{const sep=on2==='both'?sep0:1.2;const d=4.8+sep*1.15;pos=[tgt.x+side*1.5,1.95,tgt.z+d];look=[tgt.x,1.35,tgt.z];break}
    case 'medium':pos=[tgt.x+.7+side,1.75,tgt.z+5.2];look=[tgt.x,hy-.15,tgt.z];break;
    case 'close':pos=[tgt.x+.35+side*.6,hy+.1,tgt.z+3.1];look=[tgt.x,hy,tgt.z];break;
    case 'low':pos=[tgt.x+.5+side,.55,tgt.z+4.2];look=[tgt.x,hy,tgt.z];break;
    case 'high':pos=[tgt.x+side,6.5,tgt.z+6.5];look=[tgt.x,.5,tgt.z];break;
    case 'prop':{const ps=propState(sh.id,t);const ly=sh.id.startsWith('bong_')?1.75:sh.id==='banh'?.35:.25;const dd=sh.id==='banh'?1.9:2.3;pos=[ps.x+.15,ps.y+ly+(sh.id==='banh'?1.05:.6),ps.z+dd];look=[ps.x,ps.y+ly,ps.z];break}
    case 'float':pos=[tgt.x+.6,2.4,tgt.z+8];look=[tgt.x,2.9,tgt.z];break;
    case 'sky':pos=[tgt.x,2.0,tgt.z+6];look=[tgt.x+1,7,tgt.z-6];break;
    default:pos=[0,3,12];look=[0,1.2,0]}
  if(on2!=='both'&&['medium','close','low','float'].includes(sh.shot)){let y=CH[on2].root.rotation.y;y=((y+PI)%(2*PI)+2*PI)%(2*PI)-PI;y=clamp(y,-.9,.9)*.75;const dx=pos[0]-tgt.x,dz=pos[2]-tgt.z;pos[0]=tgt.x+dx*Math.cos(y)+dz*Math.sin(y);pos[2]=tgt.z-dx*Math.sin(y)+dz*Math.cos(y)}
  return {pos,look}}
function camAt(t){let cur={shot:'wide',on:'both'},prev=cur,ct=-9,cd=1;for(const e of CAMEV){if(e.t>t)break;prev=cur;cur=e;ct=e.t;cd=e.d??1.2}
  const A=shotPose(prev,t),B=shotPose(cur,t),q=ease(seg(t,ct,ct+cd));
  return {pos:A.pos.map((v,i)=>lerp(v,B.pos[i],q)),look:A.look.map((v,i)=>lerp(v,B.look[i],q))}}

// ---------- chữ trên màn hình ----------
const CARDS=evs('card'),NUMS=evs('num'),COUNT=evs('counter');
function rrect(x,y,w,h,r){cx.beginPath();cx.roundRect(x,y,w,h,r)}
function txt(s,x,y,size,fill,stroke,sw=0,weight=900){cx.font=`${weight} ${size}px Montserrat, sans-serif`;cx.textAlign='center';cx.textBaseline='middle';cx.lineJoin='round';if(stroke&&sw){cx.lineWidth=sw;cx.strokeStyle=stroke;cx.strokeText(s,x,y)}cx.fillStyle=fill;cx.fillText(s,x,y)}
function fitSize(s,size,maxw,weight=900){cx.font=`${weight} ${size}px Montserrat, sans-serif`;while(cx.measureText(s).width>maxw&&size>18){size--;cx.font=`${weight} ${size}px Montserrat, sans-serif`}return size}
function drawCards(t){for(const e of CARDS){const a=env(t,e.t,e.t+e.d,.35);if(a<=0)continue;const p=backOut(seg(t,e.t,e.t+.5));cx.save();cx.globalAlpha=a;
  if(e.style==='title'){cx.fillStyle='rgba(255,255,255,.12)';cx.fillRect(0,0,W,H);cx.translate(W/2,250);cx.scale(p,p);cx.rotate(Math.sin(t*2)*.02);const s1=fitSize(e.text,92,1150);txt(e.text,0,-40,s1,'#ff4f8b','#fff',22);if(e.sub){const s2=fitSize(e.sub,44,900);cx.font=`900 ${s2}px Montserrat, sans-serif`;const w=cx.measureText(e.sub).width+70;rrect(-w/2,30,w,78,39);cx.fillStyle='#ffd84a';cx.fill();cx.lineWidth=6;cx.strokeStyle='#5a2d00';cx.stroke();txt(e.sub,0,70,s2,'#5a2d00')}}
  else if(e.style==='question'||e.style==='answer'){cx.translate(W/2,118);cx.scale(p,p);const col=e.style==='question'?'#5b3fa8':'#1f9d55';const s=fitSize(e.text,56,1000);cx.font=`900 ${s}px Montserrat, sans-serif`;const w=Math.max(360,cx.measureText(e.text).width+90);rrect(-w/2,-56,w,112,40);cx.fillStyle='rgba(255,255,255,.95)';cx.fill();cx.lineWidth=8;cx.strokeStyle=col;cx.stroke();txt(e.text,0,2,s,col);if(e.style==='question'){txt('?',w/2-10,-50+Math.sin(t*6)*6,70,'#ffb02e','#fff',10)}}
  else if(e.style==='lesson'){cx.fillStyle='rgba(30,20,60,.45)';cx.fillRect(0,0,W,H);cx.translate(W/2,320);const s=.8+.2*p;cx.scale(s,s);rrect(-500,-200,1000,400,44);cx.fillStyle='#fffaf0';cx.fill();cx.lineWidth=12;cx.strokeStyle='#ffb02e';cx.stroke();txt(e.head||'Bài học hôm nay',0,-130,54,'#e0447a');(e.rows||[]).forEach((r,i)=>{const sz=fitSize(r,46,900,800);txt('• '+r,0,-62+i*64,sz,i%2?'#5b3fa8':'#3a2a22',null,0,800)})}
  else if(e.style==='big'){cx.translate(W/2,H/2-40);cx.scale(p,p);const s=fitSize(e.text,120,1150);txt(e.text,0,0,s,e.color||'#ff4f8b','#fff',22)}
  cx.restore()}}
function drawNums(t){for(const e of NUMS){const p=seg(t,e.t,e.t+.35),q=seg(t,e.t+(e.d||1.2)-.3,e.t+(e.d||1.2));if(p<=0||q>=1)continue;const sc=backOut(p)*(1-q*.3);cx.save();cx.globalAlpha=1-q;cx.translate(e.x??W/2,(e.y??250)-q*40);cx.scale(sc,sc);txt(String(e.text),0,0,e.size||130,e.color||'#ffd84a','#5a2d00',16);cx.restore()}}
function drawCounter(t){let cur=null,ct=-9;for(const e of COUNT){if(e.t>t)break;cur=e;ct=e.t}if(!cur||cur.n==null)return;const fl=Math.max(0,1-(t-ct)*3);cx.save();rrect(24,20,300,78,39);cx.fillStyle='rgba(255,255,255,.93)';cx.fill();cx.lineWidth=5;cx.strokeStyle='#ff4f8b';cx.stroke();
  const ic=cur.icon||'bong';if(ic==='bong'){cx.fillStyle='#e8333a';cx.beginPath();cx.ellipse(66,52,17,21,0,0,7);cx.fill();cx.strokeStyle='#fff';cx.lineWidth=2;cx.beginPath();cx.moveTo(66,73);cx.lineTo(64,86);cx.stroke()}else{cx.fillStyle='#ffc928';cx.fillRect(56,40,20,30)}
  const s=fitSize(cur.label,26,160,800);txt(cur.label,170,59,s,'#3a2a22',null,0,800);cx.save();cx.translate(286,59);cx.scale(1+fl*.5,1+fl*.5);txt(String(cur.n),0,0,46,'#ff4f8b','#fff',6);cx.restore();cx.restore()}
function subtitle(t){for(const l of LINES){if(t>=l.start-.05&&t<=l.end+.25){const col={narr:'#5b3fa8',bear:'#9a5523',bunny:'#e0447a'}[l.who];const fs=fitSize(l.text,34,1150,800);const w=cx.measureText(l.text).width+64;rrect(W/2-w/2,H-82,w,60,30);cx.fillStyle='rgba(255,255,255,.93)';cx.fill();cx.lineWidth=4;cx.strokeStyle=col;cx.stroke();txt(l.text,W/2,H-51,fs,col,null,0,800);return}}}
const FADES=evs('fade');
// ---------- hiệu ứng: kim tuyến / trái tim ----------
const FX=evs('fx');const confetti=[];(function(){let s=3;const r=()=>{s=(s*16807)%2147483647;return(s-1)/2147483646};for(let i=0;i<90;i++)confetti.push([r(),r(),r(),r()])})();
function drawFx(t){for(const e of FX){const q=seg(t,e.t,e.t+e.d);if(q<=0||q>=1)continue;
  if(e.a==='confetti'){const cols=['#ff4f8b','#ffc928','#2f7bff','#3cc45a','#9a5cff','#ff8a2a'];confetti.forEach(([a,b,c,d],i)=>{const x=a*W+Math.sin(t*2+i)*30,y=-30+((t-e.t)*(160+b*140)+c*200)%(H+60);cx.save();cx.translate(x,y);cx.rotate(t*3+i);cx.fillStyle=cols[i%6];cx.globalAlpha=Math.min(1,(1-q)*4);cx.fillRect(-6,-10,12,20);cx.restore()})}
  if(e.a==='hearts'){for(let i=0;i<6;i++){const p=((t-e.t)*.45+i/6)%1;const x=W/2+Math.sin(i*2.1+t)*220,y=H*.62-p*320;cx.save();cx.globalAlpha=(1-p)*Math.min(1,(1-q)*4);cx.translate(x,y);cx.scale(1.4,1.4);cx.fillStyle='#ff4f8b';cx.beginPath();cx.moveTo(0,10);cx.bezierCurveTo(-26,-8,-14,-30,0,-16);cx.bezierCurveTo(14,-30,26,-8,0,10);cx.fill();cx.restore()}}
  if(e.a==='stars'){for(let i=0;i<10;i++){const a=i/10*PI*2+t;const r=180+Math.sin(t*3+i)*30;const x=W/2+Math.cos(a)*r*1.6,y=H/2-60+Math.sin(a)*r*.7;cx.save();cx.globalAlpha=Math.min(1,(1-q)*4)*.9;cx.translate(x,y);cx.rotate(t*2);cx.fillStyle='#ffd84a';cx.beginPath();for(let k=0;k<10;k++){const ang=k*PI/5,rr=k%2?8:20;cx.lineTo(Math.cos(ang)*rr,Math.sin(ang)*rr)}cx.fill();cx.restore()}}}}

// ---------- vẽ một khung ----------
window.draw=function(t){
  poseChar('bunny',t);poseChar('bear',t);
  scene.updateMatrixWorld(true);
  for(const id in P){const o=P[id],st=propState(id,t);o.visible=st.vis;if(!st.vis)continue;o.scale.setScalar(st.sc);
    if(st.att){const C=CH[st.att.who];C.arms[st.att.hand].userData.hand.getWorldPosition(_v);o.position.set(_v.x+st.att.dx,_v.y+st.att.dy-(id.startsWith('bong_')?.05:.1),_v.z+.05);
      if(id.startsWith('bong_')){o.position.x+=Math.sin(t*1.7+id.length)*.04;o.rotation.z=-st.att.dx*.9+Math.sin(t*1.3+id.length)*.08}}
    else{o.position.set(st.x,st.y,st.z);if(id.startsWith('bong_')){o.position.y+=Math.sin(t*1.6+id.length)*.04;o.rotation.z=Math.sin(t*1.1+id.length)*.06}}
    if(st.fly){const q=clamp((t-st.fly.t)/st.fly.d);o.position.y+=q*q*9+q*2;o.position.x+=Math.sin(q*6)*.8*q;o.rotation.z=Math.sin(t*2)*.25;if(q>=1)o.visible=false}
    if(st.pop){const q=(t-st.pop.t)/.12;if(q>=1)o.visible=false;else o.scale.setScalar(st.sc*(1+q*.6))}}
  // nến cháy / tắt
  const blowE=evs('candles').filter(e=>e.t<=t).pop();const lit=blowE?blowE.on:true;P.banh.userData.flames.forEach((f,i)=>{f.visible=lit;f.scale.set(1,1+Math.sin(t*19+i*2)*.18,1)});
  clouds.forEach(([g,x0])=>g.position.x=x0+t*.25);
  const cam=camAt(t);camera.position.set(cam.pos[0]+Math.sin(t*.4)*.06,cam.pos[1]+Math.sin(t*.33)*.03,cam.pos[2]);camera.lookAt(cam.look[0],cam.look[1],cam.look[2]);
  sun.target.position.set(cam.look[0],0,cam.look[2]);sun.position.set(cam.look[0]-6,10,cam.look[2]+7);
  renderer.render(scene,camera);
  cx.clearRect(0,0,W,H);cx.drawImage(renderer.domElement,0,0);
  drawFx(t);drawNums(t);drawCounter(t);drawCards(t);subtitle(t);
  for(const e of FADES){const q=e.dir==='in'?1-seg(t,e.t,e.t+e.d):seg(t,e.t,e.t+e.d);if((e.dir==='in'&&t<e.t+e.d&&t>=e.t-.001)||(e.dir!=='in'&&t>=e.t)){if(q>0){cx.fillStyle=`rgba(0,0,0,${q})`;cx.fillRect(0,0,W,H)}}}
};
window.ready=(async()=>{try{await document.fonts.load('900 40px Montserrat');await document.fonts.load('800 40px Montserrat')}catch(e){}window.draw(0);return true})();
})();
