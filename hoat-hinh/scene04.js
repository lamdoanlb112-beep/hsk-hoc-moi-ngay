// ---------- scene: Tập 4 - Thỏ Bông không chịu đánh răng ----------
const BEARK=[[0,-220],[14.6,-220],[18.4,470],[200,470]];
const BUNK=[[0,1450],[6.6,1450],[9.4,780],[200,780]];
const CANDY_COLS=['#ff5d8f','#ffd84a','#3cc44a','#2f8cff','#9b4dd6','#ff9a1f'];
function candy(X,Y,col,rot,s=1){x.save();x.translate(X,Y);x.rotate(rot);x.scale(s,s);
  x.fillStyle=col;x.strokeStyle=OUT;x.lineWidth=3;
  x.beginPath();x.moveTo(-16,0);x.lineTo(-30,-12);x.lineTo(-30,12);x.closePath();x.fill();x.stroke();
  x.beginPath();x.moveTo(16,0);x.lineTo(30,-12);x.lineTo(30,12);x.closePath();x.fill();x.stroke();
  ell(0,0,18,14,col,OUT,3);x.strokeStyle='rgba(255,255,255,.8)';x.lineWidth=3;x.beginPath();x.arc(0,0,8,3.6,5.2);x.stroke();x.restore()}
function candyBag(X,Y,n){x.save();x.translate(X,Y);
  for(let i=0;i<Math.min(n,6);i++)candy(-30+i*12,-78-(i%2)*8,CANDY_COLS[i],(i-3)*.3,.8);
  x.beginPath();x.moveTo(-50,-70);x.lineTo(50,-70);x.lineTo(42,0);x.lineTo(-42,0);x.closePath();x.fillStyle='#ffb3c6';x.fill();x.lineWidth=5;x.strokeStyle=OUT;x.stroke();
  txt('KẸO',0,-34,26,'#e0447a',null,0,'900');x.restore()}
function brush(X,Y,rot,paste=1,s=1){x.save();x.translate(X,Y);x.rotate(rot);x.scale(s,s);
  rr(-70,-7,110,14,7);x.fillStyle='#2f8cff';x.fill();x.lineWidth=3;x.strokeStyle=OUT;x.stroke();
  rr(28,-16,32,12,3);x.fillStyle='#fff';x.fill();x.stroke();
  if(paste>0){x.fillStyle='#7fe3ff';x.beginPath();x.ellipse(44,-21,16*paste,6*paste,0,0,7);x.fill();x.fillStyle='#fff';x.beginPath();x.ellipse(44,-24,10*paste,3*paste,0,0,7);x.fill()}x.restore()}
function germ(X,Y,s,t,mood){x.save();x.translate(X,Y);x.scale(s,s);const wob=Math.sin(t*8)*4;
  x.fillStyle='#6fd36f';x.strokeStyle=OUT;x.lineWidth=5;x.beginPath();
  for(let i=0;i<=24;i++){const a=i/24*Math.PI*2,r=42+Math.sin(a*6+t*6)*5;x.lineTo(Math.cos(a)*r,Math.sin(a)*r+wob)}x.closePath();x.fill();x.stroke();
  x.beginPath();x.moveTo(-20,-38+wob);x.lineTo(-28,-62+wob);x.lineTo(-10,-42+wob);x.moveTo(20,-38+wob);x.lineTo(28,-62+wob);x.lineTo(10,-42+wob);x.fillStyle='#4aa84a';x.fill();x.stroke();
  ell(-14,-6+wob,9,11,'#fff',OUT,3);ell(14,-6+wob,9,11,'#fff',OUT,3);ell(-12,-4+wob,4,5,OUT);ell(16,-4+wob,4,5,OUT);
  if(mood==='scared'){ell(0,20+wob,10,12,'#7a1f1f',OUT,3)}else{x.beginPath();x.arc(0,12+wob,16,.2,Math.PI-.2);x.lineWidth=4;x.stroke()}
  x.restore()}
function toothPanel(t,a,b,mode){const p=panel(t,a,b);if(p<=0)return;x.save();x.globalAlpha=p;const X=W/2,Y=225;x.translate(X,Y);const zs=(.7+.3*backOut(seg(t,a,a+.5)))*.92;x.scale(zs,zs);
  ell(0,0,190,190,'#fff7fb','#ff7aa8',10);
  x.fillStyle='#fff';x.strokeStyle=OUT;x.lineWidth=7;x.beginPath();x.moveTo(-80,-60);x.bezierCurveTo(-90,-120,-20,-110,0,-90);x.bezierCurveTo(20,-110,90,-120,80,-60);x.bezierCurveTo(75,0,60,40,45,110);x.bezierCurveTo(35,130,20,120,15,80);x.bezierCurveTo(10,50,-10,50,-15,80);x.bezierCurveTo(-20,120,-35,130,-45,110);x.bezierCurveTo(-60,40,-75,0,-80,-60);x.closePath();x.fill();x.stroke();
  if(mode==='dirty'){ell(-30,-40,22,14,'rgba(150,120,40,.45)');ell(30,-10,16,10,'rgba(150,120,40,.45)');germ(34,-58,.75,t,'happy')}
  else{const r=seg(t,a+.6,a+2.4);germ(34+r*320,-58-r*60,.75,t,'scared');for(let i=0;i<4;i++){const q=(t*1.3+i*.25)%1;x.save();x.globalAlpha=p*(1-q);txt('✦',-60+i*40,-100-q*40,30,'#ffd84a');x.restore()}}
  ell(-28,-30,6,6,OUT);ell(28,-30,6,6,OUT);x.beginPath();x.arc(0,-10,16,.2,Math.PI-.2);x.lineWidth=5;x.strokeStyle=OUT;if(mode==='dirty'){x.beginPath();x.arc(0,2,14,Math.PI+.3,-.3)}x.stroke();
  x.restore()}
function stepCard(t){const steps=[[53.6,'1','Lấy kem đánh răng'],[57.2,'2','Chải mặt trước'],[61.2,'3','Chải mặt trong & mặt nhai'],[64.8,'4','Súc miệng thật sạch']];
  if(t<53.4||t>67.6)return;const a=seg(t,53.4,53.8)*(1-seg(t,67.2,67.6));x.save();x.globalAlpha=a;rr(30,24,480,250,26);x.fillStyle='rgba(255,255,255,.95)';x.fill();x.lineWidth=6;x.strokeStyle='#2f8cff';x.stroke();
  txt('Đánh răng đúng cách',270,58,30,'#2f8cff',null,0,'900');
  steps.forEach(([s,n,tx],i)=>{const on=t>=s;const Y=104+i*46;ell(66,Y,18,18,on?'#2f8cff':'#ddd');txt(n,66,Y+1,24,'#fff',null,0,'900');txt(tx,96,Y+1,26,on?'#3a2a22':'#aaa',null,0,on&&t<s+3.4?'900':'700','left')});x.restore()}
function zzz(X,Y,t){for(let i=0;i<3;i++){const q=(t*.6+i/3)%1;x.save();x.globalAlpha=1-q;txt('Z',X+q*40+i*6,Y-q*90,26+q*20,'#5b3fa8','#fff',5);x.restore()}}
function title(t){const p=seg(t,.3,1.1);x.save();x.translate(W/2,250);x.scale(backOut(p),backOut(p));x.rotate(Math.sin(t*2)*.03);
  txt('Thỏ Bông Tinh Nghịch',0,-40,84,'#ff5d8f','#fff',18);txt('Thỏ Bông Tinh Nghịch',0,-40,84,'#ff5d8f',null);
  rr(-400,30,800,70,35);x.fillStyle='#7fe3ff';x.fill();x.lineWidth=6;x.strokeStyle='#1f4d7a';x.stroke();txt('Tập 4: Thỏ Bông không chịu đánh răng',0,66,34,'#1f4d7a',null,0,'900');x.restore()}

function draw(t){
  x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,W,H);
  x.drawImage(bg,0,0);
  sun(t);cloud((150+t*12)%1500-150,90,1);cloud((700+t*8)%1500-150,150,.8);
  tree();
  const nap=ease(seg(t,27,28.5))*(1-ease(seg(t,31.6,32.4)));
  if(nap>0){x.fillStyle=`rgba(40,40,90,${nap*.35})`;x.fillRect(0,0,W,H)}
  const bx=path(t,BEARK),bw=moving(t,BEARK);
  const ux=path(t,BUNK),uhop=moving(t,BUNK)?(t*2.2)%1:0;
  const sleeping=t>=28.2&&t<32.2;
  const hurt=t>=32.4&&t<49;
  const brushing=t>=57.2&&t<67;
  const dance=t>=92.2&&t<96;
  const bearO={X:bx,Y:GY+30,s:.95,face:1,walk:bw?(t*1.6)%1:0,mouth:talk(t,'bear'),blink:blinkAt(t,4.3,0),mood:(t>=36&&t<39.6)?'puzzled':'happy',
    arm:(t>=88.4&&t<92)||dance||t>=112.6?.6+.3*Math.sin(t*7):0,arm2:(t>=14.6&&t<23)||(t>=49.6&&t<67)?-.95:(dance||t>=112.6?.6+.3*Math.sin(t*7+1):0),nod:(t>=76.6&&t<80.6)?t:0,sit:false};
  const buny={X:ux,Y:GY+20,s:1,face:(t>=23.2&&t<26.6)?1:-1,hop:uhop||((t>=11.4&&t<14.2)||(t>=72.8&&t<75.8)||dance?(t*2)%1:0),mouth:talk(t,'bunny'),blink:sleeping?1:blinkAt(t,3.7,.8),t,
    sit:sleeping,cheeks:hurt?.9:(t>=72.8&&t<76)?.5:0,droop:hurt?.8:0,wave:brushing||(t>=11.4&&t<16)||(t>=85&&t<87.6)||t>=112.8?t:0,squint:(t>=72.8&&t<75.8)};
  bear(bearO);
  // bear's toothbrush
  if((t>=14.6&&t<23)||(t>=49.6&&t<57.2))brush(bx+82,GY-158,-1.1,t>=53.6?ease(seg(t,53.6,54.4)):(t<23?1:0),1);
  // candy bag
  if(t<30)candyBag(ux+70,GY+20,t<11.4?6:Math.max(0,6-Math.floor((t-11.4)/0.7)));
  bunny(buny);
  // eating candies
  if(t>=11.4&&t<15.6){for(let i=0;i<6;i++){const s=11.4+i*.7;const q=seg(t,s,s+.6);if(q>0&&q<1)candy(lerp(ux+60,ux,q),lerp(GY-60,GY-120,q)-Math.sin(q*Math.PI)*70,CANDY_COLS[i],q*6,.8*(1-q*.5))}}
  // sleeping
  if(sleeping)zzz(ux-10,GY-210,t);
  // toothache: swollen cheek & tears
  if(hurt){const sw=.6+.15*Math.sin(t*6);ell(ux+34,GY-118,24*sw+10,20*sw+8,'rgba(255,120,150,.6)');for(let i=0;i<2;i++){const q=((t*1.2)+i*.5)%1;ell(ux+(i?-20:20),GY-130+q*60,5,8,`rgba(110,180,255,${1-q})`)}
    if(t<40)qmarks(ux-40,GY-300,t,33,35.2)}
  // brushing
  if(t>=57.2&&t<67.4){const sx=Math.sin(t*14)*14;brush(ux-40+sx,GY-95,0,1,.75);for(let i=0;i<6;i++){const q=((t*.9)+i/6)%1;ell(ux-10+Math.sin(i*2.3)*30,GY-120-q*60,6+q*6,6+q*6,`rgba(255,255,255,${.9-q*.9})`,`rgba(127,227,255,${.9-q*.9})`,2)}}
  // shiny smile
  if(t>=72.8&&t<77){for(let i=0;i<5;i++){const q=seg(t,72.8+i*.25,73.6+i*.25);if(q>0&&q<1){x.save();x.globalAlpha=1-q;txt('✦',ux-40+i*20,GY-140-q*50,30+q*10,'#ffd84a','#fff',3);x.restore()}}}
  // gift candy
  if(t>=85&&t<92){const q=ease(seg(t,85.4,86.4));candy(lerp(ux-40,bx+90,q),GY-150-Math.sin(q*Math.PI)*50,'#ff5d8f',t*2,.9)}
  if((t>=88.4&&t<96)){for(let i=0;i<4;i++){const p=((t-88.4)*.5+i*.25)%1;heart(lerp(bx,ux,.5)+Math.sin(i*2+t)*80,GY-260-p*140,.8+.4*Math.sin(p*3),`rgba(255,77,122,${(1-p)*.9})`)}}
  toothPanel(t,36.2,45.8,'dirty');
  toothPanel(t,68.0,72.4,'clean');
  stepCard(t);
  if(t<6.6){x.save();x.globalAlpha=1-seg(t,6,6.6);x.fillStyle='rgba(0,0,0,.18)';x.fillRect(0,0,W,H);title(t);x.restore()}
  const lp=panel(t,96.2,104.2);if(lp>0){x.save();x.globalAlpha=lp;x.fillStyle='rgba(30,20,60,.45)';x.fillRect(0,0,W,H);x.translate(W/2,300);const s=.8+.2*backOut(seg(t,96.2,96.8));x.scale(s,s);
    rr(-500,-190,1000,380,40);x.fillStyle='#fffaf0';x.fill();x.lineWidth=10;x.strokeStyle='#2f8cff';x.stroke();
    txt('Bài học hôm nay',0,-120,50,'#e0447a',null);txt('Ăn ít kẹo ngọt,',0,-35,44,'#3a2a22',null,0,'800');txt('đánh răng mỗi sáng và mỗi tối!',0,25,44,'#2f8cff',null,0,'900');
    brush(-60,115,0,1,1.4);x.restore()}
  if(t>=104.4&&t<108.6){const p=backOut(seg(t,104.4,105));x.save();x.translate(W/2,190);x.scale(p,p);txt('Bạn đã đánh răng chưa? 🪥',0,0,60,'#2f8cff','#fff',14);x.restore()}
  if(t>=109){const p=backOut(seg(t,109,109.6));x.save();x.translate(W/2,170);x.scale(p,p);txt('Hẹn gặp lại các bạn!',0,0,72,'#ff5d8f','#fff',16);x.restore()}
  if(t>=118){x.fillStyle=`rgba(0,0,0,${seg(t,118,120)})`;x.fillRect(0,0,W,H)}
  subtitle(t);
}
window.ready=(async()=>{await document.fonts.load('900 40px Montserrat');await document.fonts.load('800 40px Montserrat');buildBg();draw(0);return true})();
</script></body></html>
