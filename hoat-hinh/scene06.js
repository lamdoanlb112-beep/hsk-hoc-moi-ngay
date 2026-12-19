const LS=i=>LINES[i].start, LE=i=>LINES[i].end;
function star5(X,Y,R,fill,glow){x.save();x.translate(X,Y);if(glow){x.shadowColor='#fff6a8';x.shadowBlur=glow}
  x.beginPath();for(let i=0;i<10;i++){const a=-Math.PI/2+i*Math.PI/5,r=i%2?R*.45:R;x.lineTo(Math.cos(a)*r,Math.sin(a)*r)}x.closePath();
  x.fillStyle=fill;x.fill();x.shadowBlur=0;x.lineJoin='round';x.lineWidth=Math.max(2,R*.12);x.strokeStyle='#e0a800';x.stroke();x.restore()}
function germ(X,Y,s,t,mood,col='#6fd36f'){x.save();x.translate(X,Y);x.scale(s,s);const wob=Math.sin(t*8+X)*4;
  x.fillStyle=col;x.strokeStyle=OUT;x.lineWidth=5;x.beginPath();
  for(let i=0;i<=24;i++){const a=i/24*Math.PI*2,r=42+Math.sin(a*6+t*6)*5;x.lineTo(Math.cos(a)*r,Math.sin(a)*r+wob)}x.closePath();x.fill();x.stroke();
  ell(-14,-6+wob,9,11,'#fff',OUT,3);ell(14,-6+wob,9,11,'#fff',OUT,3);ell(-12,-4+wob,4,5,OUT);ell(16,-4+wob,4,5,OUT);
  if(mood==='scared'){ell(0,20+wob,10,12,'#7a1f1f',OUT,3)}else{x.beginPath();x.arc(0,12+wob,16,.2,Math.PI-.2);x.lineWidth=4;x.stroke()}
  x.restore()}
function title(t,label,col){const p=seg(t,.3,1.1);x.save();x.translate(W/2,250);x.scale(backOut(p),backOut(p));x.rotate(Math.sin(t*2)*.03);
  txt('Thỏ Bông Tinh Nghịch',0,-40,84,'#ff5d8f','#fff',18);txt('Thỏ Bông Tinh Nghịch',0,-40,84,'#ff5d8f',null);
  x.font=`900 36px ${F}`;const w=Math.max(560,x.measureText(label).width+90);
  rr(-w/2,30,w,70,35);x.fillStyle=col||'#ffe45c';x.fill();x.lineWidth=6;x.strokeStyle='#3b2a80';x.stroke();txt(label,0,66,36,'#3b2a80',null,0,'900');x.restore()}
function lessonPanel(t,a,b,l1,l2,deco){const lp=panel(t,a,b);if(lp<=0)return;x.save();x.globalAlpha=lp;x.fillStyle='rgba(10,10,40,.45)';x.fillRect(0,0,W,H);x.translate(W/2,300);const s=.8+.2*backOut(seg(t,a,a+.6));x.scale(s,s);
  rr(-520,-190,1040,380,40);x.fillStyle='#fffaf0';x.fill();x.lineWidth=10;x.strokeStyle='#ffc21f';x.stroke();
  txt('Bài học hôm nay',0,-120,50,'#e0447a',null);txt(l1,0,-35,42,'#3a2a22',null,0,'800');txt(l2,0,25,46,'#3b2a80',null,0,'900');
  if(deco)deco(t);else star5(0,120,30,'#ffe45c',0);x.restore()}
function bubbles(t,a,b,X,Y,spread){if(t<a||t>b)return;const al=seg(t,a,a+.5)*(1-seg(t,b-.6,b));for(let i=0;i<16;i++){const q=((t-a)*.35+i/16)%1;const bx=X+Math.sin(i*2.3+t*1.5)*spread*(.4+q),by=Y-q*330;const r=8+(i%5)*5;
  x.save();x.globalAlpha=al*(1-q*.7);ell(bx,by,r,r,'rgba(200,240,255,.35)','rgba(255,255,255,.9)',2.5);ell(bx-r*.35,by-r*.35,r*.25,r*.2,'rgba(255,255,255,.9)');x.restore()}}
function stepCard(t,titleTx,steps,col,X=30,Y=24,wd=500){if(!steps.length)return;const a0=steps[0][0]-.3,a1=steps[steps.length-1][0]+3.6;if(t<a0||t>a1)return;const a=seg(t,a0,a0+.4)*(1-seg(t,a1-.4,a1));
  const h=70+steps.length*44;x.save();x.globalAlpha=a;rr(X,Y,wd,h,26);x.fillStyle='rgba(255,255,255,.95)';x.fill();x.lineWidth=6;x.strokeStyle=col;x.stroke();
  txt(titleTx,X+wd/2,Y+34,30,col,null,0,'900');
  steps.forEach(([s,n,tx],i)=>{const on=t>=s;const yy=Y+78+i*44;ell(X+36,yy,18,18,on?col:'#ddd');txt(n,X+36,yy+1,24,'#fff',null,0,'900');txt(tx,X+66,yy+1,25,on?'#3a2a22':'#aaa',null,0,on&&t<s+3.2?'900':'700','left')});x.restore()}
function sparkle(X,Y,t,n=6,R=70,col='#fff8c0'){for(let i=0;i<n;i++){const q=(t*.8+i/n)%1;star5(X+Math.cos(i*1.05+t)*R*(.5+q),Y-q*90+Math.sin(i)*20,7+4*(1-q),col,10)}}
function endFade(t){if(t>=TOTAL-2){x.fillStyle=`rgba(0,0,0,${seg(t,TOTAL-2,TOTAL)})`;x.fillRect(0,0,W,H)}}
function bye(t,a,msg){if(t<a)return;const p=backOut(seg(t,a,a+.6));x.save();x.translate(W/2,330);x.scale(p,p);txt(msg,0,0,64,'#ffe45c','#3b2a80',14);x.restore()}
const READY=`window.ready=(async()=>{await document.fonts.load('900 40px Montserrat');await document.fonts.load('800 40px Montserrat');buildBg();draw(0);return true})();`;

// ---------- scene: Tập 6 - Rửa tay thật sạch ----------
const SINK={x:640};
function castle(X,Y,p){if(p<=0)return;x.save();x.translate(X,Y);const s=p;x.scale(s,s);const C='#e8c27a',D='#b8904a';
  [[-70,-60,46,60],[24,-60,46,60],[-38,-110,76,110]].forEach(([a,b,w,h])=>{rr(a,b,w,h,6);x.fillStyle=C;x.fill();x.lineWidth=4;x.strokeStyle=D;x.stroke()});
  for(const [a,b,w] of [[-70,-60,46],[24,-60,46],[-38,-110,76]])for(let i=0;i<w;i+=16){rr(a+i,b-10,10,12,2);x.fillStyle=C;x.fill();x.stroke()}
  x.fillStyle='#ff5d8f';x.beginPath();x.moveTo(0,-110);x.lineTo(0,-150);x.lineTo(26,-140);x.lineTo(0,-130);x.fill();x.strokeStyle=OUT;x.lineWidth=3;x.beginPath();x.moveTo(0,-110);x.lineTo(0,-152);x.stroke();
  rr(-12,-34,24,34,10);x.fillStyle=D;x.fill();x.restore()}
function bucket(X,Y){x.save();x.translate(X,Y);x.fillStyle='#2f8cff';x.beginPath();x.moveTo(-26,-44);x.lineTo(26,-44);x.lineTo(18,0);x.lineTo(-18,0);x.closePath();x.fill();x.lineWidth=4;x.strokeStyle=OUT;x.stroke();x.beginPath();x.arc(0,-44,26,Math.PI,0);x.stroke();x.restore()}
function cake(X,Y,n,s=1){x.save();x.translate(X,Y);x.scale(s,s);ell(0,0,70,16,'#fff',OUT,4);
  const P=[[-36,-16],[0,-18],[36,-16],[-18,-42],[18,-42]];for(let i=0;i<n;i++){const [a,b]=P[i];rr(a-18,b-18,36,26,6);x.fillStyle='#f5c26b';x.fill();x.lineWidth=3;x.strokeStyle=OUT;x.stroke();rr(a-18,b-20,36,10,5);x.fillStyle='#ff8fb1';x.fill();ell(a,b-22,5,5,'#e8333a')}x.restore()}
function dirt(X,Y,a){if(a<=0)return;x.save();x.globalAlpha=a;[[-34,-66,9],[-26,-80,7],[30,-70,9],[38,-84,6],[22,-58,6],[-40,-52,5]].forEach(([dx,dy,r])=>ell(X+dx,Y+dy,r,r*.8,'#8a6a3a'));x.restore()}
function sink(t,a){if(a<=0)return;x.save();x.globalAlpha=a;const X=SINK.x,Y=GY+20;
  rr(X-26,Y-150,52,150,8);x.fillStyle='#cfd8e3';x.fill();x.lineWidth=5;x.strokeStyle=OUT;x.stroke();
  x.beginPath();x.ellipse(X,Y-160,120,34,0,0,Math.PI);x.lineTo(X-120,Y-160);x.fillStyle='#eef6ff';x.fill();x.stroke();ell(X,Y-160,120,22,'#fff',OUT,5);ell(X,Y-158,96,14,'#bfe6ff');
  rr(X+70,Y-226,16,64,6);x.fillStyle='#9aa7b6';x.fill();x.stroke();rr(X+30,Y-232,56,16,8);x.fill();x.stroke();
  const flow=(t>=LS(10)&&t<LS(11))||(t>=LS(15)&&t<LE(15)+.4);if(flow){x.fillStyle='rgba(120,200,255,.8)';rr(X+32,Y-216,10,50+Math.sin(t*30)*3,5);x.fill()}
  rr(X-104,Y-196,44,28,10);x.fillStyle='#ffb3c6';x.fill();x.lineWidth=4;x.stroke();ell(X-90,Y-196,5,5,'#fff');x.restore()}
function germPanel(t,a,b){const p=panel(t,a,b);if(p<=0)return;x.save();x.globalAlpha=p;const X=W/2,Y=235;x.translate(X,Y);const zs=(.7+.3*backOut(seg(t,a,a+.5)))*.92;x.scale(zs,zs);
  ell(0,0,200,170,'#fff7f0','#8a6a3a',10);x.save();x.beginPath();x.ellipse(0,0,192,162,0,0,7);x.clip();
  ell(0,40,120,150,'#fbfbff',OUT,6);[[-60,-50],[-20,-80],[20,-84],[60,-60]].forEach(([a2,b2])=>ell(a2,b2,22,60,'#fbfbff',OUT,5));
  [[-40,0],[30,30],[0,-40],[50,-10],[-50,60]].forEach(([dx,dy],i)=>germ(dx,dy,.42,t+i,'happy',['#6fd36f','#b48cff','#ffb347','#6fd36f','#ff7aa8'][i]));x.restore();
  txt('🔍',150,-120,54,null,null);x.restore()}
function draw(t){
  x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,W,H);x.drawImage(bg,0,0);sun(t);cloud(180+t*6%400,110,1);cloud(760+t*4%300,80,.8);
  const wash0=LS(9)+2, washEnd=LE(18)+.2;
  const toSink=t>=wash0&&t<washEnd;
  // keyframes
  const BUNK=[[0,1450],[6.8,1450],[9.6,380],[wash0,380],[wash0+2.4,455],[washEnd,455],[washEnd+2.2,420],[400,420]];
  const BEARK=[[0,1500],[LS(3),1500],[LS(3)+3.6,880],[wash0,880],[wash0+2.4,840],[washEnd,840],[washEnd+2.2,700],[400,700]];
  const sa=seg(t,wash0,wash0+1)*(1-seg(t,washEnd,washEnd+1));
  castle(200,GY+28,backOut(seg(t,LS(1),LS(1)+1.2))*(t>=washEnd+2?1:1));bucket(330,GY+30);
  sink(t,sa);
  const ux=path(t,BUNK),uhop=moving(t,BUNK)?(t*2.2)%1:0,bx=path(t,BEARK),bw=moving(t,BEARK);
  const sit=(t>=LS(1)&&t<wash0)||t>=washEnd+2.2;
  const eating=t>=LS(19)-.3;
  // cake
  const cakeN=eating?Math.min(5,Math.max(1,5-Math.floor((t-LS(19))/1.2))):5;
  if(t>=LS(3)){if(t<wash0)cake(bx-110,GY-40,5,.8);else if(t>=washEnd){cake((ux+bx)/2,GY+46,cakeN,.9)}else cake(980,GY+46,5,.8)}
  const scrub=t>=LS(10)&&t<LE(15);
  bear({X:bx,Y:GY+30,s:.95,face:-1,walk:bw?(t*1.6)%1:0,mouth:talk(t,'bear'),blink:blinkAt(t,4.3,0),mood:(t>=LS(6)&&t<LE(6))?'stern':'happy',sit:t>=washEnd+2.2,
    arm:scrub?.7+.25*Math.sin(t*9):(t>=LS(6)&&t<LE(6)?.9:0),arm2:scrub?.7+.25*Math.sin(t*9+1):(t>=LS(4)&&t<LE(4)?.6+.3*Math.sin(t*7):0),nod:(t>=LS(18)&&t<LE(18))?t:0});
  bunny({X:ux,Y:GY+20,s:1,face:1,hop:uhop||((t>=LS(2)&&t<LE(2))||(t>=LS(17)&&t<LE(17))?(t*2)%1:0),mouth:talk(t,'bunny'),blink:blinkAt(t,3.7,.8),t,sit,
    droop:(t>=LS(8)&&t<LE(8)+.5)?.8:0,cheeks:(t>=LS(17)&&t<LE(17)+1)||eating?.6:0,wave:(t>=LS(5)&&t<LE(5))||scrub||(t>=LS(17)&&t<LE(17))||t>=LS(23)?t:0,squint:eating&&t<LE(19)});
  dirt(ux,GY+20,t>=LS(1)+2&&t<LS(10)+2?1-seg(t,LS(10)+1,LS(10)+2):0);
  if(t>=LS(8)&&t<LE(8)){qmarks(ux,GY-230,t,LS(8),LE(8))}
  bubbles(t,LS(10),LE(16)+1,SINK.x,GY-140,90);
  // germs fleeing
  if(t>=LS(16)&&t<LE(16)+2){for(let i=0;i<5;i++){const q=seg(t,LS(16)+i*.3,LS(16)+i*.3+2.2);germ(lerp(SINK.x,1400,q),GY-150-i*40-Math.sin(q*9)*20,.5,t+i,'scared',['#6fd36f','#b48cff','#ffb347','#6fd36f','#ff7aa8'][i])}}
  if(t>=LS(17)&&t<LE(17)+1)sparkle(ux,GY-120,t);
  germPanel(t,LS(7)-.2,LE(8)+.3);
  stepCard(t,'6 bước rửa tay',[[LS(10),'1','Làm ướt, xoa xà phòng'],[LS(11),'2','Chà lòng bàn tay'],[LS(12),'3','Chà mu bàn tay'],[LS(13),'4','Chà kẽ ngón tay'],[LS(14),'5','Xoay chà ngón cái'],[LS(15),'6','Chà đầu ngón, xả nước']],'#2f8cff',24,24,470);
  if(t<6.6){x.save();x.globalAlpha=1-seg(t,6,6.6);x.fillStyle='rgba(0,0,0,.18)';x.fillRect(0,0,W,H);title(t,'Tập 6: Rửa tay thật sạch 🧼');x.restore()}
  lessonPanel(t,LS(20)-.2,LE(21)+.4,'Rửa tay với xà phòng','trước khi ăn và sau khi chơi!',tt=>{for(let i=0;i<5;i++){const q=((tt*.4)+i/5)%1;ell(-120+i*60,120-q*30,10+i%3*4,10+i%3*4,'rgba(200,240,255,.5)','#7fc8ff',3)}});
  bye(t,LS(22),'Hẹn gặp lại các bạn! 👋');
  endFade(t);subtitle(t);
}
window.ready=(async()=>{await document.fonts.load('900 40px Montserrat');await document.fonts.load('800 40px Montserrat');buildBg();draw(0);return true})();
</script></body></html>
