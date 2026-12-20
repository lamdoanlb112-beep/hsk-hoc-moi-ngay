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

// ---------- scene: Tập 11 - Giáng sinh ấm áp ----------
const PINE={x:640,y:GY+10};
const ORN=[[-40,-120,'#e8333a'],[50,-170,'#ffd23f'],[-60,-220,'#2f8cff'],[30,-270,'#9b4dd6'],[-20,-330,'#ff7aa8']];
const SNOW=[];{let s=9;const r=()=>{s=(s*16807)%2147483647;return s/2147483647};for(let i=0;i<90;i++)SNOW.push([r()*W,r()*H,r()*3+2,r()*2+.6])}
function snowGround(){x.fillStyle='rgba(255,255,255,.75)';x.beginPath();x.moveTo(0,GY-10);for(let i=0;i<=W;i+=40)x.lineTo(i,GY-14-Math.sin(i/90)*8);x.lineTo(W,H);x.lineTo(0,H);x.fill()}
function snow(t){for(const [sx,sy,r,v] of SNOW){const y=(sy+t*40*v)%H,xx=sx+Math.sin(t+sy)*20;ell(xx,y,r,r,'rgba(255,255,255,.9)')}}
function pine(t,orn,star,lights){const X=PINE.x,Y=PINE.y;x.fillStyle='#7a4f22';x.fillRect(X-22,Y-40,44,50);
 [[0,-60,190,150],[0,-170,155,140],[0,-270,115,130]].forEach(([dx,dy,w,h])=>{x.fillStyle='#1f7a3a';x.beginPath();x.moveTo(X-w,Y+dy);x.lineTo(X,Y+dy-h);x.lineTo(X+w,Y+dy);x.closePath();x.fill();x.lineWidth=5;x.strokeStyle='#0f4f24';x.stroke();x.fillStyle='rgba(255,255,255,.8)';x.beginPath();x.moveTo(X-w,Y+dy);x.quadraticCurveTo(X,Y+dy-18,X+w,Y+dy);x.quadraticCurveTo(X,Y+dy-4,X-w,Y+dy);x.fill()});
 if(lights){for(let i=0;i<18;i++){const yy=Y-80-i*17,w=(170-i*8),xx=X+Math.sin(i*2.1)*w*.6;const on=.5+.5*Math.sin(t*5+i);ell(xx,yy,6,6,`hsla(${i*40},90%,${55+on*20}%,1)`)}}
 for(let i=0;i<orn;i++){const [dx,dy,c]=ORN[i];ell(X+dx,Y+dy,16,16,c,OUT,3);ell(X+dx-5,Y+dy-5,4,4,'rgba(255,255,255,.7)')}
 if(star>0){const s=backOut(star);x.save();x.translate(X,Y-410);x.scale(s,s);star5(0,0,34,'#ffe45c',lights?40:10);x.restore()}}
function gift(X,Y,col,s=1){x.save();x.translate(X,Y);x.scale(s,s);rr(-28,-40,56,42,5);x.fillStyle=col;x.fill();x.lineWidth=3;x.strokeStyle=OUT;x.stroke();x.fillStyle='#ffd23f';x.fillRect(-5,-40,10,42);x.fillRect(-28,-24,56,8);ell(-10,-44,10,7,'#ffd23f',OUT,2);ell(10,-44,10,7,'#ffd23f',OUT,2);x.restore()}
function scarf(X,Y){x.save();x.translate(X,Y);rr(-40,-10,80,20,8);x.fillStyle='#e8333a';x.fill();x.fillStyle='#fff';for(let i=-36;i<36;i+=16)x.fillRect(i,-10,6,20);rr(20,-10,18,46,6);x.fillStyle='#e8333a';x.fill();x.restore()}
function honey(X,Y){rr(X-24,Y-50,48,50,12);x.fillStyle='#ffb21f';x.fill();x.lineWidth=4;x.strokeStyle=OUT;x.stroke();rr(X-28,Y-58,56,12,6);x.fillStyle='#c97a1f';x.fill();x.stroke();txt('MẬT',X,Y-24,15,'#7a3f00',null,0,'900')}
function draw(t){
  x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,W,H);x.drawImage(bg,0,0);
  x.fillStyle='rgba(120,150,200,.45)';x.fillRect(0,0,W,GY);snowGround();
  let orn=0;for(let i=0;i<5;i++)if(t>=LS(5+i))orn=i+1;
  const starP=seg(t,LS(11)+2,LS(11)+2.8),lights=t>=LS(12);
  pine(t,orn,starP,lights);
  if(t<LS(13))for(const [gx,c] of [[520,'#e8333a'],[770,'#2f8cff']])gift(gx,GY+30,c,.9);
  const BUNK=[[0,-200],[LS(2)-1.5,-200],[LS(2),430],[LS(11)-.2,430],[LS(11)+1.2,560],[LS(12)+.5,560],[LS(12)+1.8,450],[400,450]];
  const BEARK=[[0,1500],[LS(3)-2,1500],[LS(3),860],[LS(11)-.2,860],[LS(11)+1.2,700],[LS(12)+.5,700],[LS(12)+1.8,840],[400,840]];
  const ux=path(t,BUNK),bx=path(t,BEARK);const uhop=moving(t,BUNK)?(t*2.2)%1:0,bw=moving(t,BEARK);
  const lift=t>=LS(11)+1.2&&t<LS(12)+.5?Math.sin(seg(t,LS(11)+1.2,LS(12)+.5)*Math.PI)*260:0;
  const hanging=t>=LS(5)&&t<LE(9);let cur=-1;for(let i=0;i<5;i++)if(t>=LS(5+i)&&t<LE(5+i))cur=i;
  bear({X:bx,Y:GY+30,s:.95,face:-1,walk:bw?(t*1.6)%1:0,mouth:talk(t,'bear'),blink:blinkAt(t,4.3,0),mood:'happy',
    arm:(cur%2===1)||lift>0?.9:0,arm2:(t>=LS(3)&&t<LE(3))||(t>=LS(17)&&t<LE(17))?.6+.3*Math.sin(t*7):(lift>0?.9:0),nod:(t>=LS(17)&&t<LE(17))?t:0});
  bunny({X:ux,Y:GY+20-lift,s:1,face:1,hop:uhop||((t>=LS(12)&&t<LE(12))?(t*2)%1:0),mouth:talk(t,'bunny'),blink:blinkAt(t,3.7,.8),t,
    cheeks:(t>=LS(12)&&t<LE(12))||t>=LS(16)?.6:0,wave:(cur%2===0&&cur>=0)||lift>0||(t>=LS(2)&&t<LE(2))||t>=LS(21)?t:0});
  if(t>=LS(14)){scarf(bx-10,GY-120)}
  if(t>=LS(15)){honey(ux+40,GY-60)}
  if(t>=LS(13)&&t<LS(14)){gift(ux+60,GY-70,'#e8333a',.8);gift(bx-80,GY-80,'#2f8cff',.8)}
  if(cur>=0){const [dx,dy]=ORN[cur];bigNum(String(cur+1),PINE.x+dx+90,PINE.y+dy-40,t,LS(5+cur))}
  if(lights&&t<LE(12)+2)sparkle(PINE.x,PINE.y-300,t,10,140);
  if(t>=LS(16)&&t<LE(17)+.5){for(let i=0;i<4;i++){const p=((t-LS(16))*.5+i*.25)%1;heart((bx+ux)/2+Math.sin(i*2+t)*90,GY-260-p*140,.8+.4*Math.sin(p*3),`rgba(255,77,122,${(1-p)*.9})`)}}
  snow(t);
  if(t<6.6){x.save();x.globalAlpha=1-seg(t,6,6.6);x.fillStyle='rgba(0,0,0,.18)';x.fillRect(0,0,W,H);title(t,'Tập 11: Giáng sinh ấm áp 🎄');x.restore()}
  lessonPanel(t,LS(18)-.2,LE(19)+.4,'Giáng sinh là dịp để yêu thương,','chia sẻ và cảm ơn nhau!',tt=>{gift(-60,140,'#e8333a',1);gift(60,140,'#2f8cff',1)});
  bye(t,LS(20),'Giáng sinh vui vẻ! 🎄');
  endFade(t);subtitle(t);
}
window.ready=(async()=>{await document.fonts.load('900 40px Montserrat');await document.fonts.load('800 40px Montserrat');buildBg();draw(0);return true})();
</script></body></html>
