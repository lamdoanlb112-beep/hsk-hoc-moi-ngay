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

// ---------- scene: Tập 9 - Ăn rau xanh mau lớn ----------
function table(X,Y){rr(X-230,Y-18,460,22,8);x.fillStyle='#c98a4b';x.fill();x.lineWidth=5;x.strokeStyle='#7a4f22';x.stroke();x.fillStyle='#8a5a2b';x.fillRect(X-200,Y+4,18,90);x.fillRect(X+182,Y+4,18,90);x.strokeRect(X-200,Y+4,18,90);x.strokeRect(X+182,Y+4,18,90)}
function plate(X,Y,n,push){x.save();x.translate(X+push,Y);ell(0,0,90,22,'#fff',OUT,4);ell(0,-2,66,14,'#f2f2f2');
 const V=['carrot','broc','tom','corn'];for(let i=0;i<n;i++){veg(V[i%4],-45+i*30,-16,.45)}x.restore()}
function veg(k,X,Y,s){x.save();x.translate(X,Y);x.scale(s,s);
 if(k==='carrot'){x.rotate(.5);x.fillStyle='#ff8a1f';x.beginPath();x.moveTo(-20,-36);x.lineTo(20,-36);x.lineTo(0,56);x.closePath();x.fill();x.lineWidth=4;x.strokeStyle=OUT;x.stroke();x.fillStyle='#3cc44a';for(const d of[-12,0,12]){x.beginPath();x.ellipse(d,-50,6,16,d/30,0,7);x.fill()}}
 else if(k==='broc'){x.fillStyle='#7fbf4a';x.fillRect(-10,0,20,46);x.strokeStyle=OUT;x.lineWidth=4;x.strokeRect(-10,0,20,46);[[-24,-8,24],[0,-22,28],[24,-8,24],[-10,8,20],[12,8,20]].forEach(([a,b,r])=>ell(a,b,r,r,'#2f9e44',OUT,4))}
 else if(k==='tom'){ell(0,0,44,40,'#e8333a',OUT,4);ell(-14,-14,10,7,'rgba(255,255,255,.6)');x.fillStyle='#3cc44a';for(let i=0;i<5;i++){x.save();x.translate(0,-38);x.rotate(i*1.25);x.beginPath();x.ellipse(0,-10,5,14,0,0,7);x.fill();x.restore()}}
 else if(k==='corn'){x.rotate(-.3);ell(0,0,22,48,'#ffd23f',OUT,4);x.fillStyle='#e0a800';for(let r=-36;r<=36;r+=12)for(let c=-12;c<=12;c+=8)ell(c,r,3,4,'#e0a800');x.fillStyle='#6fcf5a';x.beginPath();x.moveTo(-22,30);x.quadraticCurveTo(-40,-10,-18,-46);x.lineTo(-6,20);x.fill();x.beginPath();x.moveTo(22,30);x.quadraticCurveTo(40,-10,18,-46);x.lineTo(6,20);x.fill()}
 x.restore()}
function vegCard(t,k,a,b,name,benefit,col){const p=panel(t,a,b);if(p<=0)return;x.save();x.globalAlpha=p;x.translate(W/2,190);const s=.6+.4*backOut(seg(t,a,a+.5));x.scale(s,s);
 rr(-260,-130,520,260,34);x.fillStyle='#fff';x.fill();x.lineWidth=12;x.strokeStyle=col;x.stroke();veg(k,-140,0,1.7);txt(name,60,-40,46,col,null,0,'900');txt(benefit,60,30,30,'#3a2a22',null,0,'800');x.restore()}
function honey(X,Y){rr(X-26,Y-56,52,56,12);x.fillStyle='#ffb21f';x.fill();x.lineWidth=4;x.strokeStyle=OUT;x.stroke();rr(X-30,Y-64,60,14,6);x.fillStyle='#c97a1f';x.fill();x.stroke();txt('MẬT',X,Y-26,16,'#7a3f00',null,0,'900')}
function powerBar(t,a,b,X,Y){if(t<a||t>b)return;const p=seg(t,a,a+2.5);x.save();x.globalAlpha=1-seg(t,b-.5,b);rr(X-80,Y,160,24,12);x.fillStyle='#fff';x.fill();x.lineWidth=4;x.strokeStyle=OUT;x.stroke();rr(X-76,Y+4,152*p,16,8);x.fillStyle='#3cc44a';x.fill();txt('💪 SỨC KHỎE',X,Y-18,20,'#2f7a2a','#fff',5);x.restore()}
function draw(t){
  x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,W,H);x.drawImage(bg,0,0);sun(t);cloud(200+t*6%400,110,1);cloud(860+t*4%300,90,.8);
  const play0=LS(13)-.4;const inPlay=t>=play0&&t<LE(15)+1;
  const tA=t<play0||t>=LE(15)+1;
  const TX=640;
  if(tA){table(TX,GY-40);honey(TX+180,GY-58)}
  const eaten=t>=LS(11)?Math.min(4,Math.floor((t-LS(11))*1.2)):0;
  const push=t>=LS(4)&&t<LS(10)?60*seg(t,LS(4),LS(4)+.8):0;
  if(tA&&!(t>=LE(15)+1))plate(TX,GY-70,t>=LS(12)?Math.max(0,4-eaten):4,push);
  if(t>=LE(15)+1)plate(TX,GY-70,0,0);
  let ux=330,bx=960,uhop=0,bw=false;
  if(t<LS(1)+1){ux=lerp(-150,330,ease(seg(t,6.6,LS(1)+1)));uhop=t>6.6&&t<LS(1)+1?(t*2.2)%1:0}
  if(t<LS(2)+1){bx=lerp(1450,960,ease(seg(t,LS(2)-1,LS(2)+1)));bw=t>LS(2)-1&&t<LS(2)+1}
  if(inPlay){const q=t-play0;ux=640+Math.sin(q*1.3)*420;bx=640+Math.sin(q*1.3+1.4)*420;uhop=(t*2.2)%1;bw=true}
  if(tA&&!inPlay){table(TX,GY-40)}
  bear({X:bx,Y:GY+30,s:.95,face:inPlay?(Math.cos(t-play0+1.4)>0?1:-1):-1,walk:bw?(t*2)%1:0,mouth:talk(t,'bear'),blink:blinkAt(t,4.3,0),mood:(t>=LS(3)&&t<LS(10))?'puzzled':'happy',
    arm:(t>=LS(10)&&t<LE(11)+2)?.7+.3*Math.sin(t*8):0,arm2:(t>=LS(13)&&t<LE(13))?.6+.3*Math.sin(t*7):0,nod:(t>=LS(11)&&t<LE(11))?t:0});
  bunny({X:ux,Y:GY+20,s:1,face:inPlay?(Math.cos(t-play0)>0?1:-1):1,hop:uhop||((t>=LS(2)&&t<LE(2))||(t>=LS(15)&&t<LE(15))?(t*2)%1:0),mouth:talk(t,'bunny'),blink:blinkAt(t,3.7,.8),t,
    cheeks:(t>=LS(15)&&t<LE(15)+1)?.6:0,wave:(t>=LS(5)&&t<LE(9))||(t>=LS(15)&&t<LE(15))||t>=LS(19)?t:0});
  if(t>=LS(3)&&t<LE(3))txt('🙅',bx+80,GY-260,48,null,null);
  vegCard(t,'carrot',LS(6)-.15,LE(6)+.4,'CÀ RỐT','👀 Mắt sáng tinh','#ff8a1f');
  vegCard(t,'broc',LS(7)-.15,LE(7)+.4,'BÔNG CẢI','💪 Cơ thể khỏe','#2f9e44');
  vegCard(t,'tom',LS(8)-.15,LE(8)+.4,'CÀ CHUA','😊 Da hồng hào','#e8333a');
  vegCard(t,'corn',LS(9)-.15,LE(9)+.4,'BẮP NGÔ','⚡ Nhiều năng lượng','#e0a800');
  if(t>=LS(11)&&t<LE(12)+1)sparkle(bx,GY-220,t,6,60,'#ffe45c');
  powerBar(t,LS(12),LE(13)+.5,bx,GY-330);
  if(t<6.6){x.save();x.globalAlpha=1-seg(t,6,6.6);x.fillStyle='rgba(0,0,0,.18)';x.fillRect(0,0,W,H);title(t,'Tập 9: Ăn rau xanh mau lớn 🥦');x.restore()}
  lessonPanel(t,LS(16)-.2,LE(17)+.4,'Ăn nhiều rau xanh và trái cây','để khỏe mạnh, mau lớn!',tt=>{['carrot','broc','tom','corn'].forEach((k,i)=>veg(k,-150+i*100,120,.6))});
  bye(t,LS(18),'Hẹn gặp lại các bạn! 🥕');
  endFade(t);subtitle(t);
}
window.ready=(async()=>{await document.fonts.load('900 40px Montserrat');await document.fonts.load('800 40px Montserrat');buildBg();draw(0);return true})();
</script></body></html>
