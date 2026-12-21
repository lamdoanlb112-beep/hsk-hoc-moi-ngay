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

const SNOW=[];{let s=7;const r=()=>{s=(s*16807)%2147483647;return s/2147483647};for(let i=0;i<80;i++)SNOW.push([r()*W,r()*H,r()*3+2,r()*2+.6])}
function snow(t){for(const [sx,sy,r,v] of SNOW){const y=(sy+t*40*v)%H,xx=sx+Math.sin(t+sy)*20+((t*60)%W)*.05;ell(xx,y,r,r,'rgba(255,255,255,.9)')}}
function snowGround(){x.fillStyle='rgba(255,255,255,.8)';x.beginPath();x.moveTo(0,GY-10);for(let i=0;i<=W;i+=40)x.lineTo(i,GY-14-Math.sin(i/90)*8);x.lineTo(W,H);x.lineTo(0,H);x.fill()}
const ITEMS=[['Mũ len','#e8333a'],['Khăn quàng','#2f8cff'],['Áo khoác','#ffb21f'],['Găng tay','#3fbf5f'],['Ủng','#9b4dd6']];
function icon(i,X,Y,s=1){x.save();x.translate(X,Y);x.scale(s,s);const c=ITEMS[i][1];x.lineWidth=4;x.strokeStyle=OUT;
 if(i==0){x.beginPath();x.arc(0,10,34,Math.PI,0);x.closePath();x.fillStyle=c;x.fill();x.stroke();rr(-38,6,76,14,6);x.fillStyle='#fff';x.fill();x.stroke();ell(0,-28,10,10,'#fff',OUT,3)}
 else if(i==1){rr(-40,-10,80,20,8);x.fillStyle=c;x.fill();x.stroke();rr(18,-10,18,50,6);x.fill();x.stroke()}
 else if(i==2){x.beginPath();x.moveTo(-34,-30);x.lineTo(34,-30);x.lineTo(40,36);x.lineTo(-40,36);x.closePath();x.fillStyle=c;x.fill();x.stroke();x.beginPath();x.moveTo(0,-30);x.lineTo(0,36);x.stroke();ell(-8,0,3,3,OUT);ell(-8,18,3,3,OUT)}
 else if(i==3){ell(-20,0,16,20,c,OUT,4);ell(20,0,16,20,c,OUT,4);ell(-34,-4,6,10,c,OUT,3);ell(34,-4,6,10,c,OUT,3)}
 else{rr(-38,-30,26,50,8);x.fillStyle=c;x.fill();x.stroke();rr(12,-30,26,50,8);x.fill();x.stroke()}
 x.restore()}
function snowman(X,Y,p,scarf){if(p<=0)return;x.save();x.globalAlpha=Math.min(1,p*2);const s=backOut(Math.min(1,p));x.translate(X,Y);x.scale(s,s);ell(0,-50,60,55,'#fff',OUT,4);ell(0,-140,42,40,'#fff',OUT,4);ell(-14,-148,5,5,OUT);ell(14,-148,5,5,OUT);x.fillStyle='#ff8a1f';x.beginPath();x.moveTo(0,-138);x.lineTo(30,-132);x.lineTo(0,-128);x.fill();
 if(scarf){rr(-40,-108,80,18,8);x.fillStyle='#e8333a';x.fill();x.lineWidth=3;x.strokeStyle=OUT;x.stroke()}x.restore()}
function draw(t){
  x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,W,H);x.drawImage(bg,0,0);
  x.fillStyle='rgba(120,150,200,.45)';x.fillRect(0,0,W,GY);snowGround();
  let worn=0;for(let i=0;i<5;i++)if(t>=LS(5+i)+1)worn=i+1;
  const cold=t<LS(10);const shiver=cold&&t>LS(1)?Math.sin(t*40)*3:0;
  const ux=520+shiver,bx=860;
  bear({X:bx,Y:GY+30,s:.95,face:-1,mouth:talk(t,'bear'),blink:blinkAt(t,4.3,0),mood:'happy',arm:(t>=LS(5)&&t<LE(9))?.9:0,arm2:(t>=LS(12)&&t<LE(12))?.7:0});
  bunny({X:ux,Y:GY+20,s:1,face:1,hop:(t>=LS(10)&&t<LE(10))||(t>=LS(13)&&t<LE(13))?(t*2.4)%1:0,mouth:talk(t,'bunny'),blink:blinkAt(t,3.7,.8),t,cheeks:cold?0:.6,squint:(t>=LS(2)&&t<LS(2)+.8)?1:0,wave:t>=LS(16)?t:0});
  // worn items on bunny
  if(worn>=3)icon(2,ux,GY-40,.9);if(worn>=5)icon(4,ux+8,GY+10,.7);if(worn>=2)icon(1,ux,GY-95,.8);if(worn>=4){icon(3,ux,GY-55,.6)}if(worn>=1)icon(0,ux,GY-205,.8);
  // shown item
  let cur=-1;for(let i=0;i<5;i++)if(t>=LS(5+i)&&t<LS(5+i)+1)cur=i;
  if(cur>=0){const q=seg(t,LS(5+cur),LS(5+cur)+1);icon(cur,lerp(bx-90,ux,q*q),GY-200+Math.sin(q*Math.PI)*-60,1);}
  for(let i=0;i<5;i++)if(t>=LS(5+i)&&t<LE(5+i)+.3){bigNum(String(i+1),bx-150,GY-300,t,LS(5+i));txt(ITEMS[i][0],bx-150,GY-230,34,'#fff',OUT,7)}
  if(t>=LS(5)&&t<LE(9)+.5){for(let i=0;i<5;i++){x.globalAlpha=i<worn?.35:1;icon(i,180,90+i*95,.75);x.globalAlpha=1}}
  snowman(1080,GY+20,seg(t,LS(11),LS(11)+3.5),t>=LS(12)+1);
  if(t>=LS(12)&&t<LE(13)+1)sparkle(1080,GY-150,t,7,90);
  if(t>=LS(10)&&t<LE(10)+1)sparkle(ux,GY-150,t,8,110);
  snow(t);
  if(t<6.6){x.save();x.globalAlpha=1-seg(t,6,6.6);x.fillStyle='rgba(0,0,0,.18)';x.fillRect(0,0,W,H);title(t,'Tập 14: Mặc ấm khi trời lạnh 🧣');x.restore()}
  lessonPanel(t,LS(14)-.2,LE(15)+.4,'Trời lạnh: đội mũ, quàng khăn,','mặc áo ấm để không bị ốm!',tt=>{icon(0,-90,150,.9);icon(1,0,150,.9);icon(2,90,150,.9)});
  bye(t,LS(16),'Hẹn gặp lại! 🧣');
  endFade(t);subtitle(t);
}
window.ready=(async()=>{await document.fonts.load('900 40px Montserrat');await document.fonts.load('800 40px Montserrat');buildBg();draw(0);return true})();
</script></body></html>
