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

// ---------- scene: Tập 8 - Chơi cùng nhau vui hơn ----------
function ball(X,Y,r,rot){x.save();x.translate(X,Y);x.rotate(rot);const C=['#e8333a','#ffd23f','#2f8cff','#3cc44a','#ff8a1f','#9b4dd6'];
  for(let i=0;i<6;i++){x.beginPath();x.moveTo(0,0);x.arc(0,0,r,i*Math.PI/3,(i+1)*Math.PI/3);x.closePath();x.fillStyle=C[i];x.fill()}
  ell(0,0,r*.22,r*.22,'#fff');ell(0,0,r,r,null,OUT,4);ell(-r*.35,-r*.4,r*.22,r*.12,'rgba(255,255,255,.6)',null,0,-.6);x.restore()}
function draw(t){
  x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,W,H);x.drawImage(bg,0,0);sun(t);cloud(420+t*6%400,110,1);cloud(900+t*4%300,80,.8);tree();
  const sadA=LS(5), sadB=LS(9);
  const BEARK=[[0,1500],[LS(3)-2.6,1500],[LS(3)-.2,920],[sadA+.4,920],[sadA+3.6,330],[LE(10)+.2,330],[LE(10)+2.4,420],[400,420]];
  const BUNK=[[0,640],[LE(10)+.2,640],[LE(10)+2.4,880],[400,880]];
  const bx=path(t,BEARK),bw=moving(t,BEARK),ux=path(t,BUNK),uhop=moving(t,BUNK)?(t*2.2)%1:0;
  const sitBear=t>=sadA+3.6&&t<LS(9)+.6;
  const tossing=t>=LS(6)&&t<LE(6)+.4;
  const roll0=LS(8),roll1=LS(8)+3.2;
  const pass0=LS(12)+2.2,pass1=LE(12)+.2;
  // ball position
  let BX,BY,R=34,rot=t*2;
  if(t<roll0){BX=ux+62;BY=GY-92;if(tossing){const q=((t-LS(6))/1.3)%1;BX=ux+50;BY=GY-120-Math.sin(q*Math.PI)*210}rot=tossing?t*6:0}
  else if(t<roll1){const q=ease(seg(t,roll0,roll1));BX=lerp(ux+62,bx+70,q);BY=lerp(GY-92,GY+10,Math.min(1,q*3))-(q<.33?Math.sin(q*3*Math.PI)*40:0);rot=-q*18}
  else if(t<LS(10)){const q=seg(t,LS(9)+.4,LE(9));BX=lerp(bx+70,bx+90,q);BY=lerp(GY+10,GY-150,q)}
  else if(t<pass0){const q=ease(seg(t,LS(10)+.6,LE(10)));BX=lerp(bx+90,ux-34,q);BY=GY-150-Math.sin(q*Math.PI)*120}
  else if(t<pass1){const n=5,d=(pass1-pass0)/n,k=Math.min(n-1,Math.floor((t-pass0)/d)),q=(t-pass0-k*d)/d;const from=k%2?bx+60:ux-34,to=k%2?ux-34:bx+60;BX=lerp(from,to,q);BY=GY-160-Math.sin(q*Math.PI)*200;rot=t*7;
    if(q<.35)bigNum(String(k+1),from,GY-330,t,pass0+k*d)}
  else{BX=(ux+bx)/2;BY=GY-30+Math.abs(Math.sin(t*3))*-60}
  bear({X:bx,Y:GY+30,s:.95,face:t<sadA+.4||t>=LE(10)+.2?-1:(t<sadA+3.6?-1:1),walk:bw?(t*1.6)%1:0,mouth:talk(t,'bear'),blink:blinkAt(t,4.3,0),mood:(t>=LS(4)&&t<LS(9))?'puzzled':'happy',sit:sitBear,
    arm:(t>=LS(9)&&t<LE(9))?.9:0,arm2:(t>=LS(3)&&t<LE(3))||(t>=LS(11)&&t<LE(11))||(t>=LS(14)&&t<LE(14))?.6+.3*Math.sin(t*7):0,nod:(t>=LS(11)&&t<LE(11))?t:0});
  bunny({X:ux,Y:GY+20,s:1,face:t<LE(10)+.2?(t>=LS(9)?-1:1):-1,hop:uhop||((t>=LS(2)&&t<LE(2))||(t>=LS(13)&&t<LE(13))||(t>=LS(15)&&t<LE(15))?(t*2)%1:0),mouth:talk(t,'bunny'),blink:blinkAt(t,3.7,.8),t,
    droop:(t>=LS(7)&&t<LS(9))?.85:0,cheeks:(t>=LS(10)&&t<LE(10))?.5:(t>=LS(13)&&t<LE(15))?.6:0,hold:(t<roll0&&!tossing)?0:0,wave:tossing||(t>=LS(4)&&t<LE(4))||(t>=pass0&&t<pass1)||t>=LS(19)?t:0});
  ball(BX,BY,R,rot);
  if(t>=LS(4)&&t<LE(4)){txt('😤',ux-60,GY-230,48,null,null)}
  if(sitBear&&t>=sadA+3.6&&t<LS(8)){const q=(t*.6)%1;x.save();x.globalAlpha=.8*(1-q);txt('💧',bx+40,GY-240+q*30,28,null,null);x.restore();cloud(bx-60,GY-330,.45)}
  if(t>=LS(7)&&t<LE(7))qmarks(ux,GY-240,t,LS(7),LE(7));
  if(t>=LS(13)&&t<LE(15)){for(let i=0;i<4;i++){const p=((t-LS(13))*.5+i*.25)%1;heart((bx+ux)/2+Math.sin(i*2+t)*90,GY-250-p*140,.8+.4*Math.sin(p*3),`rgba(255,77,122,${(1-p)*.9})`)}}
  if(t>=LS(11)&&t<LE(11)+.6)sparkle(bx,GY-200,t);
  if(t<6.6){x.save();x.globalAlpha=1-seg(t,6,6.6);x.fillStyle='rgba(0,0,0,.18)';x.fillRect(0,0,W,H);title(t,'Tập 8: Chơi cùng nhau vui hơn ⚽');x.restore()}
  lessonPanel(t,LS(16)-.2,LE(17)+.4,'Biết chia sẻ đồ chơi','sẽ có thêm nhiều bạn và vui hơn!',tt=>{heart(-60,120,1.4);heart(60,120,1.4,'#ffb347')});
  bye(t,LS(18),'Hẹn gặp lại các bạn! 👋');
  endFade(t);subtitle(t);
}
window.ready=(async()=>{await document.fonts.load('900 40px Montserrat');await document.fonts.load('800 40px Montserrat');buildBg();draw(0);return true})();
</script></body></html>
