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

const FC=['#e8333a','#ffd23f','#9b4dd6','#ff7aa8','#ff8a1f'],FX=[400,520,640,760,880];
function flower(X,Y,c,g,bloom,t){const h=20+g*110;x.lineWidth=7;x.strokeStyle='#2f9a45';x.beginPath();x.moveTo(X,Y);x.quadraticCurveTo(X+Math.sin(t*1.5+X)*8,Y-h/2,X,Y-h);x.stroke();
 if(g>.3){ell(X+14,Y-h*.45,14,7,'#3fbf5f',OUT,2,-.5);ell(X-14,Y-h*.6,14,7,'#3fbf5f',OUT,2,.5)}
 if(bloom>0){const s=backOut(bloom);x.save();x.translate(X,Y-h);x.scale(s,s);for(let i=0;i<6;i++){const a=i*Math.PI/3+t*.3;ell(Math.cos(a)*22,Math.sin(a)*22,16,16,c,OUT,3)}ell(0,0,14,14,'#ffe45c',OUT,3);x.restore()}else if(g>0){ell(X,Y-h,8,8,'#3fbf5f',OUT,2)}}
function can(X,Y,tilt){x.save();x.translate(X,Y);x.rotate(tilt);rr(-30,-30,60,50,10);x.fillStyle='#2f8cff';x.fill();x.lineWidth=4;x.strokeStyle=OUT;x.stroke();x.beginPath();x.moveTo(28,-10);x.lineTo(70,-40);x.lineWidth=9;x.strokeStyle='#2f8cff';x.stroke();x.restore()}
function drops(X,Y,t){for(let i=0;i<6;i++){const q=(t*2+i/6)%1;ell(X+i*6-15,Y+q*90,4,7,'rgba(80,160,255,.9)')}}
function bee(X,Y,t){x.save();x.translate(X,Y);ell(-6,-14,10,7,'rgba(220,240,255,.85)',OUT,2,Math.sin(t*30)*.4);ell(6,-14,10,7,'rgba(220,240,255,.85)',OUT,2,-Math.sin(t*30)*.4);ell(0,0,18,13,'#ffd23f',OUT,3);x.fillStyle=OUT;x.fillRect(-4,-12,5,24);x.fillRect(7,-11,4,22);x.restore()}
function draw(t){
  x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,W,H);x.drawImage(bg,0,0);
  x.fillStyle='#8a5a2b';rr(340,GY-6,600,30,14);x.fill();
  const g=seg(t,LS(5),LS(6)+.5);
  for(let i=0;i<5;i++){const b=t>=LS(7+i)?seg(t,LS(7+i),LS(7+i)+.7):0;if(t>=LS(1)+i*.5)flower(FX[i],GY,FC[i],g,b,t);if(t<LS(5))ell(FX[i],GY,7,5,'#5a3a1b')}
  const water=t>=LS(4)&&t<LS(5);const ux=water?path(t,[[0,FX[0]-60],[LS(4),FX[0]-60],[LS(5),FX[4]-60],[400,FX[4]-60]]):(t<LS(4)?240:240);
  bear({X:1060,Y:GY+30,s:.95,face:-1,mouth:talk(t,'bear'),blink:blinkAt(t,4.3,0),mood:'happy',arm:(t>=LS(3)&&t<LE(3))||(t>=LS(14)&&t<LE(14))?.8:0,nod:(t>=LS(14)&&t<LE(14))?t:0});
  bunny({X:ux,Y:GY+20,s:1,face:1,hop:water?(t*2)%1:((t>=LS(12)&&t<LE(12))?(t*2.4)%1:0),mouth:talk(t,'bunny'),blink:blinkAt(t,3.7,.8),t,cheeks:t>=LS(12)?.6:0,wave:t>=LS(18)?t:0});
  if(water){can(ux+60,GY-120,.5);drops(ux+120,GY-150,t)}
  if(t>=LS(5)&&t<LS(6)+1)sparkle(640,GY-140,t,8,200);
  let cur=-1;for(let i=0;i<5;i++)if(t>=LS(7+i)&&t<LE(7+i)+.3)cur=i;if(cur>=0)bigNum(String(cur+1),FX[cur],GY-230,t,LS(7+cur));
  if(t>=LS(13)&&t<LS(16)){const p=t-LS(13);bee(640+Math.sin(p*1.3)*260,GY-180+Math.sin(p*3)*30,t)}
  if(t>=LS(12)&&t<LE(12)+1)sparkle(640,GY-120,t,10,260);
  if(t<6.6){x.save();x.globalAlpha=1-seg(t,6,6.6);x.fillStyle='rgba(0,0,0,.18)';x.fillRect(0,0,W,H);title(t,'Tập 13: Vườn hoa của Thỏ Bông 🌷');x.restore()}
  lessonPanel(t,LS(16)-.2,LE(17)+.4,'Cây cần nước, ánh nắng','và chăm sóc mỗi ngày!',tt=>{flower(0,190,'#ff7aa8',1,1,tt)});
  bye(t,LS(18),'Hẹn gặp lại! 🌷');
  endFade(t);subtitle(t);
}
window.ready=(async()=>{await document.fonts.load('900 40px Montserrat');await document.fonts.load('800 40px Montserrat');buildBg();draw(0);return true})();
</script></body></html>
