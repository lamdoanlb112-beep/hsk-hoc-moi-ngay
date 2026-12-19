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

// ---------- scene: Tập 7 - Cùng học màu sắc ----------
const COLS=[['#e8333a','ĐỎ','apple'],['#ffd23f','VÀNG','sun'],['#3cc44a','XANH LÁ','leaf'],['#2f8cff','XANH DƯƠNG','sky'],['#ff8a1f','CAM','carrot'],['#9b4dd6','TÍM','grape']];
const EASEL={x:560,y:GY};
function easel(t,prog){const X=EASEL.x,Y=EASEL.y;x.strokeStyle='#8b5a2b';x.lineWidth=12;x.lineCap='round';x.beginPath();x.moveTo(X-90,Y+10);x.lineTo(X-40,Y-300);x.moveTo(X+90,Y+10);x.lineTo(X+40,Y-300);x.moveTo(X,Y-300);x.lineTo(X,Y+20);x.stroke();x.lineCap='butt';
  rr(X-150,Y-330,300,220,10);x.fillStyle='#fffdf5';x.fill();x.lineWidth=7;x.strokeStyle='#8b5a2b';x.stroke();
  // early painting: a little house & flower
  x.save();x.beginPath();x.rect(X-145,Y-325,290,210);x.clip();
  if(prog<=0){rr(X-80,Y-200,70,60,4);x.fillStyle='#ffb347';x.fill();x.fillStyle='#e8333a';x.beginPath();x.moveTo(X-90,Y-200);x.lineTo(X-45,Y-240);x.lineTo(X,Y-200);x.fill();ell(X+70,Y-170,14,14,'#ff7aa8');x.fillStyle='#3cc44a';x.fillRect(X+68,Y-160,4,40)}
  for(let i=0;i<6;i++){const p=seg(prog,i/6,(i+1)/6);if(p<=0)continue;x.strokeStyle=COLS[i][0];x.lineWidth=16;x.beginPath();x.arc(X,Y-120,120-i*16,Math.PI,Math.PI+Math.PI*p);x.stroke()}
  x.restore()}
function can(X,Y,col,rot=0,s=1){x.save();x.translate(X,Y);x.rotate(rot);x.scale(s,s);rr(-16,-30,32,30,6);x.fillStyle='#e6e6ea';x.fill();x.lineWidth=3;x.strokeStyle=OUT;x.stroke();ell(0,-30,16,6,col,OUT,3);x.restore()}
function splat(X,Y,col,p){if(p<=0)return;const s=backOut(p);x.save();x.translate(X,Y);x.scale(s,s*.45);x.fillStyle=col;x.beginPath();for(let i=0;i<=16;i++){const a=i/16*Math.PI*2,r=34+Math.sin(i*2.7)*10;x.lineTo(Math.cos(a)*r,Math.sin(a)*r)}x.fill();x.restore()}
function icon(k,X,Y,s,t){x.save();x.translate(X,Y);x.scale(s,s);
  if(k==='apple')apple(0,0,2.2);
  else if(k==='sun'){x.rotate(t*.6);x.fillStyle='#ffd23f';for(let i=0;i<10;i++){x.rotate(Math.PI/5);x.beginPath();x.moveTo(0,-44);x.lineTo(9,-62);x.lineTo(-9,-62);x.fill()}ell(0,0,38,38,'#ffd23f','#e0a800',4)}
  else if(k==='leaf'){x.rotate(-.5);ell(0,0,26,50,'#3cc44a',OUT,4);x.strokeStyle='#1f7a2a';x.lineWidth=4;x.beginPath();x.moveTo(0,-46);x.lineTo(0,60);x.stroke()}
  else if(k==='sky'){rr(-60,-42,120,84,16);x.fillStyle='#69c3ff';x.fill();x.lineWidth=4;x.strokeStyle=OUT;x.stroke();cloud(-30,6,.5)}
  else if(k==='carrot'){x.rotate(.5);x.fillStyle='#ff8a1f';x.beginPath();x.moveTo(-20,-36);x.lineTo(20,-36);x.lineTo(0,56);x.closePath();x.fill();x.lineWidth=4;x.strokeStyle=OUT;x.stroke();x.fillStyle='#3cc44a';for(const d of[-12,0,12]){x.beginPath();x.ellipse(d,-50,6,16,d/30,0,7);x.fill()}}
  else if(k==='grape'){[[-20,-24],[0,-24],[20,-24],[-10,-4],[10,-4],[0,16]].forEach(([a,b])=>ell(a,b,13,13,'#9b4dd6',OUT,3));x.fillStyle='#3cc44a';x.beginPath();x.ellipse(8,-46,14,7,.4,0,7);x.fill()}
  x.restore()}
function colorCard(t,i,a,b){const p=panel(t,a,b);if(p<=0)return;const [col,name,k]=COLS[i];x.save();x.globalAlpha=p;x.translate(W/2,190);const s=.6+.4*backOut(seg(t,a,a+.5));x.scale(s,s);
  rr(-230,-130,460,260,34);x.fillStyle='#fff';x.fill();x.lineWidth=12;x.strokeStyle=col;x.stroke();icon(k,-110,0,1.2,t);
  txt(name,80,-10,name.length>6?50:66,col,'#3a2a22',name.length>6?0:0);ell(80,62,30,30,col,OUT,4);x.restore()}
function palette(t,a,b){if(t<a||t>b)return;const al=seg(t,a,a+.4)*(1-seg(t,b-.4,b));x.save();x.globalAlpha=al;rr(W/2-330,26,660,90,45);x.fillStyle='rgba(255,255,255,.95)';x.fill();x.lineWidth=5;x.strokeStyle='#3b2a80';x.stroke();
  const step=(b-a-1)/6;for(let i=0;i<6;i++){const on=t>=a+.6+i*step;const pk=on&&t<a+.6+(i+1)*step;const X=W/2-275+i*110;ell(X,71,pk?34:26,pk?34:26,COLS[i][0],OUT,pk?6:3)}x.restore()}
function rainbowSky(a){if(a<=0)return;x.save();x.globalAlpha=a*.85;for(let i=0;i<6;i++){x.strokeStyle=COLS[i][0];x.lineWidth=22;x.beginPath();x.arc(W/2,GY+60,560-i*22,Math.PI*1.08,Math.PI*1.92);x.stroke()}x.restore()}
function draw(t){
  x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,W,H);x.drawImage(bg,0,0);sun(t);cloud(180+t*6%400,110,1);cloud(820+t*4%300,90,.8);
  rainbowSky(seg(t,LS(16),LS(16)+1.5));
  const spill=LS(4);
  const prog=seg(t,LS(15),LE(15)+1.2);
  easel(t,prog);
  // paint box & cans
  const fly=seg(t,spill,spill+.8);
  const home=[[220,GY+40],[260,GY+40],[300,GY+40],[340,GY+40],[380,GY+40],[420,GY+40]];
  const land=[[360,GY+70],[470,GY+105],[580,GY+80],[760,GY+110],[860,GY+70],[980,GY+105]];
  rr(200,GY+40,240,46,8);x.fillStyle='#d9a05b';x.fill();x.lineWidth=4;x.strokeStyle='#8a5a2b';x.stroke();
  for(let i=0;i<6;i++){const pick=LS(7+i);const back=seg(t,pick-.2,pick+.8);let X,Y,r=0;
    if(t<spill){[X,Y]=home[i];}else if(back<=0){X=lerp(home[i][0],land[i][0],fly);Y=lerp(home[i][1],land[i][1],fly)-Math.sin(fly*Math.PI)*160;r=fly*6+i}else{X=lerp(land[i][0],home[i][0],ease(back));Y=lerp(land[i][1],home[i][1],ease(back))-Math.sin(back*Math.PI)*80;r=0}
    if(t>=spill+.6)splat(land[i][0],land[i][1]+8,COLS[i][0],seg(t,spill+.6,spill+1)*(1-seg(t,pick,pick+1)));
    can(X,Y,COLS[i][0],r)}
  // stone
  ell(150,GY+66,26,14,'#9aa1a8',OUT,4);
  const BUNK=[[0,-200],[LS(2)-.4,-200],[LS(2)+1.4,-60],[LS(3)+2,-60],[spill,330],[400,330]];
  const BEARK=[[0,820],[400,820]];
  const ux=path(t,BUNK),uhop=moving(t,BUNK)?(t*2.4)%1:0,bx=path(t,BEARK);
  const trip=t>=spill-.5&&t<spill+1.4;
  const painting=(t<LS(2))||(t>=LS(15)&&t<LE(15)+1.2);
  bear({X:bx,Y:GY+30,s:.95,face:-1,mouth:talk(t,'bear'),blink:blinkAt(t,4.3,0),mood:(t>=spill&&t<LE(5))?'puzzled':'happy',
    arm:painting?.7+.3*Math.sin(t*6):0,arm2:(t>=LS(6)&&t<LE(6))||(t>=LS(14)&&t<LE(14))?.6+.3*Math.sin(t*7):0,nod:(t>=LS(17)&&t<LE(17))?t:0});
  bunny({X:ux,Y:GY+20+(trip?Math.sin(seg(t,spill-.5,spill+1.4)*Math.PI)*30:0),s:1,face:1,hop:uhop,mouth:talk(t,'bunny'),blink:blinkAt(t,3.7,.8),t,
    droop:(t>=LS(5)&&t<LE(6))?.9:0,cheeks:(t>=LS(16)&&t<LE(16)+1)?.7:0,wave:(t>=LS(2)&&t<LE(2))||(t>=LS(15)&&t<LE(15)+1)||(t>=LS(16)&&t<LE(16))||t>=LS(22)?t:0});
  if(trip&&t>=spill-.2&&t<spill+.8){for(let i=0;i<5;i++){const q=seg(t,spill-.2,spill+.8);star5(ux-40+i*20,GY-200-q*30,10,'#ffe45c',0)}}
  if(t>=LS(5)&&t<LE(5))qmarks(ux,GY-240,t,LS(5),LE(5));
  for(let i=0;i<6;i++)colorCard(t,i,LS(7+i)-.15,LE(7+i)+.5);
  palette(t,LS(13)-.2,LE(13)+.4);
  if(t>=LS(16)&&t<LE(16)+1)sparkle(W/2,GY-300,t,8,140);
  if(t<6.6){x.save();x.globalAlpha=1-seg(t,6,6.6);x.fillStyle='rgba(0,0,0,.18)';x.fillRect(0,0,W,H);title(t,'Tập 7: Cùng học màu sắc 🎨');x.restore()}
  lessonPanel(t,LS(19)-.2,LE(20)+.4,'Làm sai thì nói lời xin lỗi','và cùng nhau sửa lại nhé!',tt=>{for(let i=0;i<6;i++)ell(-150+i*60,120,18,18,COLS[i][0],OUT,3)});
  bye(t,LS(21),'Hẹn gặp lại các bạn! 🌈');
  endFade(t);subtitle(t);
}
window.ready=(async()=>{await document.fonts.load('900 40px Montserrat');await document.fonts.load('800 40px Montserrat');buildBg();draw(0);return true})();
</script></body></html>
