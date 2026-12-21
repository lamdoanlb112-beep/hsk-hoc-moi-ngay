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

const BC=['#e8333a','#ffd23f','#2f8cff','#3fbf5f','#ff7aa8'];
function block(X,Y,c,n){rr(X-45,Y-60,90,60,8);x.fillStyle=c;x.fill();x.lineWidth=4;x.strokeStyle=OUT;x.stroke();txt(String(n),X,Y-18,30,'#fff',OUT,5)}
function tower(n,X,t,fall){for(let i=0;i<n;i++){let bx=X,by=GY+10-i*60;if(fall>0){bx+=(i%2?1:-1)*fall*(60+i*40);by+=fall*i*60;x.save();x.translate(bx,by-30);x.rotate((i%2?1:-1)*fall*1.2);x.translate(-bx,-by+30)}block(bx,by,BC[i%5],i+1);if(fall>0)x.restore()}}
function carrot(X,Y){x.save();x.translate(X,Y);x.rotate(.5);x.fillStyle='#ff8a1f';x.beginPath();x.moveTo(-14,0);x.lineTo(14,0);x.lineTo(0,70);x.closePath();x.fill();x.lineWidth=3;x.strokeStyle=OUT;x.stroke();x.fillStyle='#3fbf5f';ell(-6,-8,6,14,'#3fbf5f');ell(6,-8,6,14,'#3fbf5f');x.restore()}
function draw(t){
  x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,W,H);x.drawImage(bg,0,0);
  const TX=640;
  if(t<LS(3)+1){tower(5,TX,t,0)}else if(t<LS(8)){tower(5,TX,t,Math.min(1,seg(t,LS(3)+1,LS(3)+1.8)))}
  else{let n=0;for(let i=0;i<5;i++)if(t>=LS(8+i))n=i+1;tower(n,TX,t,0)}
  const ux=430,bx=860,hop=(t>=LS(2)&&t<LE(2))||(t>=LS(3)&&t<LS(3)+1.2)?(t*2.4)%1:0;
  const sad=t>=LS(4)&&t<LS(6);
  bear({X:bx,Y:GY+30,s:.95,face:-1,mouth:talk(t,'bear'),blink:blinkAt(t,4.3,0),mood:sad?'puzzled':'happy',arm:(t>=LS(14)&&t<LS(16))?.9:0,arm2:(t>=LS(8)&&t<LE(12)&&((t-LS(8))%2>1))?.8:0,nod:(t>=LS(6)&&t<LE(6))||(t>=LS(16)&&t<LE(16))?t:0});
  bunny({X:ux,Y:GY+20,s:1,face:1,hop,mouth:talk(t,'bunny'),blink:blinkAt(t,3.7,.8),t,cheeks:(t>=LS(5)&&t<LE(5))||(t>=LS(15)&&t<LE(15))?.7:0,droop:t>=LS(5)&&t<LE(5)?1:0,wave:t>=LS(19)?t:0});
  if(t>=LS(14)&&t<LS(15))carrot(bx-70,GY-140);if(t>=LS(15))carrot(ux+60,GY-120);
  let cur=-1;for(let i=0;i<5;i++)if(t>=LS(8+i)&&t<LE(8+i)+.3)cur=i;if(cur>=0)bigNum(String(cur+1),TX+130,GY-80-cur*60,t,LS(8+cur));
  if(t>=LS(4)&&t<LS(5))qmarks(bx,GY-260,t,LS(4),LE(4));
  if(t>=LS(13)&&t<LE(13)+1.5)sparkle(TX,GY-200,t,8,120);
  if(t>=LS(15)&&t<LE(16)+.5){for(let i=0;i<4;i++){const p=((t-LS(15))*.5+i*.25)%1;heart((bx+ux)/2+Math.sin(i*2+t)*90,GY-260-p*140,.8,`rgba(255,77,122,${(1-p)*.9})`)}}
  if(t<6.6){x.save();x.globalAlpha=1-seg(t,6,6.6);x.fillStyle='rgba(0,0,0,.18)';x.fillRect(0,0,W,H);title(t,'Tập 12: Cảm ơn và xin lỗi 💛');x.restore()}
  lessonPanel(t,LS(17)-.2,LE(18)+.4,'Làm sai → nói "Xin lỗi"','Được giúp → nói "Cảm ơn"',tt=>{heart(0,150,1.6)});
  bye(t,LS(19),'Hẹn gặp lại! 💛');
  endFade(t);subtitle(t);
}
window.ready=(async()=>{await document.fonts.load('900 40px Montserrat');await document.fonts.load('800 40px Montserrat');buildBg();draw(0);return true})();
</script></body></html>
