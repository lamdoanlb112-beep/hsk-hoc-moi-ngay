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

// ---------- scene: Tập 10 - Dọn dẹp đồ chơi ----------
const TOYS=[['ball',300,GY+10,0],['block',420,GY+40,1],['teddy',560,GY+5,2],['ball',700,GY+45,0],['block',820,GY+15,1],['teddy',930,GY+45,2],['block',1060,GY+20,1],['ball',180,GY+45,0]];
const BOX=[[300,GY+20,'#e8333a'],[460,GY+20,'#ffd23f'],[620,GY+20,'#3cc44a']];
function toy(k,X,Y,s=1,r=0){x.save();x.translate(X,Y);x.rotate(r);x.scale(s,s);
 if(k==='ball'){const C=['#e8333a','#fff','#2f8cff'];for(let i=0;i<6;i++){x.beginPath();x.moveTo(0,0);x.arc(0,0,22,i*Math.PI/3,(i+1)*Math.PI/3);x.closePath();x.fillStyle=C[i%3];x.fill()}ell(0,0,22,22,null,OUT,3)}
 else if(k==='block'){rr(-20,-20,40,40,5);x.fillStyle='#ffb347';x.fill();x.lineWidth=3;x.strokeStyle=OUT;x.stroke();txt('A',0,1,24,'#a04a00',null,0,'900')}
 else{ell(0,6,18,20,'#c98a4b',OUT,3);ell(0,-18,16,15,'#c98a4b',OUT,3);ell(-12,-30,6,6,'#c98a4b',OUT,3);ell(12,-30,6,6,'#c98a4b',OUT,3);ell(-5,-20,2.5,2.5,OUT);ell(5,-20,2.5,2.5,OUT);ell(0,-13,4,3,OUT)}
 x.restore()}
function box(X,Y,col,n,label){rr(X-60,Y-60,120,70,8);x.fillStyle=col;x.fill();x.lineWidth=5;x.strokeStyle=OUT;x.stroke();txt(label,X,Y-24,20,'#fff',OUT,5);if(n)txt('×'+n,X,Y+26,22,col,'#fff',6)}
function draw(t){
  x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,W,H);x.drawImage(bg,0,0);sun(t);cloud(200+t*6%400,110,1);cloud(860+t*4%300,90,.8);tree();
  const boxesOn=t>=LS(9)+.5;const pick0=LS(13)+.6,pick1=LE(13)+1.0;
  if(boxesOn){const a=seg(t,LS(9)+.5,LS(9)+1.2);x.save();x.globalAlpha=a;[['BÓNG',0],['KHỐI GỖ',1],['GẤU BÔNG',2]].forEach(([lb,i])=>{const hl=(t>=LS(10+i)&&t<LE(10+i)+.4)?1+.08*Math.sin(t*10):1;x.save();x.translate(BOX[i][0],BOX[i][1]);x.scale(hl,hl);x.translate(-BOX[i][0],-BOX[i][1]);
   const cnt=TOYS.filter((q,k)=>q[3]===i&&t>=pick0+k*(pick1-pick0)/TOYS.length+.6).length;box(BOX[i][0],BOX[i][1],BOX[i][2],cnt,lb);x.restore()});x.restore()}
  TOYS.forEach((q,k)=>{const [kind,X,Y,b]=q;const tk=pick0+k*(pick1-pick0)/TOYS.length;const p=seg(t,tk,tk+.6);if(p>=1)return;const sc=t<LS(1)?0:backOut(seg(t,LS(1)+k*.2,LS(1)+k*.2+.5));if(sc<=0)return;
   const tx=lerp(X,BOX[b][0],ease(p)),ty=lerp(Y,BOX[b][1]-40,ease(p))-Math.sin(p*Math.PI)*120;toy(kind,tx,ty,sc*1.5,p*6)});
  const trip=LS(5);
  const BUNK=[[0,300],[LS(2)+1,300],[LS(3)+2,-200],[LS(6)-1.6,-200],[LS(6),760],[400,760]];
  const BEARK=[[0,1500],[LS(4)-2,1500],[trip,1000],[400,1000]];
  let ux=path(t,BUNK),bx=path(t,BEARK);const uhop=moving(t,BUNK)?(t*2.2)%1:0,bw=moving(t,BEARK);
  const picking=t>=pick0&&t<pick1;if(picking){ux=640+Math.sin((t-pick0)*1.6)*420;bx=700+Math.sin((t-pick0)*1.6+2.2)*400}
  const fall=t>=trip+.3&&t<LS(7)+.6;
  bear({X:bx,Y:GY+30+(fall?20:0),s:.95,face:-1,walk:bw||picking?(t*1.8)%1:0,mouth:talk(t,'bear'),blink:fall?.8:blinkAt(t,4.3,0),mood:(t>=LS(4)&&t<LS(7))?'puzzled':'happy',sit:fall,
    arm:picking?.6+.3*Math.sin(t*8):(t>=LS(10)&&t<LE(12))?.9:0,arm2:(t>=LS(7)&&t<LE(7))||(t>=LS(15)&&t<LE(15))?.6+.3*Math.sin(t*7):0,nod:(t>=LS(15)&&t<LE(15))?t:0});
  bunny({X:ux,Y:GY+20,s:1,face:t<LS(3)?1:(picking?(Math.cos((t-pick0)*1.6)>0?1:-1):1),hop:uhop||((t>=LS(14)&&t<LE(14))?(t*2)%1:0),mouth:talk(t,'bunny'),blink:blinkAt(t,3.7,.8),t,
    droop:(t>=LS(6)&&t<LE(6))?.8:0,cheeks:(t>=LS(14)&&t<LE(16))?.6:0,wave:(t>=LS(2)&&t<LE(2))||picking||(t>=LS(14)&&t<LE(14))||t>=LS(20)?t:0});
  if(fall&&t<trip+1.6){for(let i=0;i<5;i++)star5(bx-60+i*30,GY-230-Math.sin(t*6+i)*10,10,'#ffe45c',0)}
  if(t>=LS(14)&&t<LE(14)+1)sparkle(640,GY-200,t,8,200);
  if(t<6.6){x.save();x.globalAlpha=1-seg(t,6,6.6);x.fillStyle='rgba(0,0,0,.18)';x.fillRect(0,0,W,H);title(t,'Tập 10: Dọn dẹp đồ chơi 🧸');x.restore()}
  lessonPanel(t,LS(17)-.2,LE(18)+.4,'Chơi xong cất đồ chơi đúng chỗ','nhà gọn gàng, an toàn hơn!',tt=>{['ball','block','teddy'].forEach((k,i)=>toy(k,-90+i*90,120,1.2))});
  bye(t,LS(19),'Hẹn gặp lại các bạn! 🧸');
  endFade(t);subtitle(t);
}
window.ready=(async()=>{await document.fonts.load('900 40px Montserrat');await document.fonts.load('800 40px Montserrat');buildBg();draw(0);return true})();
</script></body></html>
