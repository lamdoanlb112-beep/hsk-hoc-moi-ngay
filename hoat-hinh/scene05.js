// ---------- scene: Tập 5 - Cùng đếm sao trên trời ----------
const BEARK=[[0,-220],[14.4,-220],[18.6,520],[200,520]];
const BUNK=[[0,1450],[6.8,1450],[10.0,800],[200,800]];
const STARS=[[400,110],[500,190],[590,95],[680,175],[770,80],[860,165],[950,70],[1010,200],[1040,280],[1200,250]];
const NUMS=['1','2','3','4','5','6','7','8','9','10'];
const ST=[25.4,27.4,29.4,31.4,33.4,35.4,37.4,39.4,41.4,43.4];
const RECAP=[102.9,103.5,104.1,104.7,105.3,106.0,106.6,107.2,107.8,108.5];
// small background stars (fixed)
const SMALL=[];{let s=7;const r=()=>{s=(s*16807)%2147483647;return s/2147483647};for(let i=0;i<70;i++)SMALL.push([r()*W,r()*360,r()*2+1,r()*6])}
function star5(X,Y,R,fill,glow){x.save();x.translate(X,Y);if(glow){x.shadowColor='#fff6a8';x.shadowBlur=glow}
  x.beginPath();for(let i=0;i<10;i++){const a=-Math.PI/2+i*Math.PI/5,r=i%2?R*.45:R;x.lineTo(Math.cos(a)*r,Math.sin(a)*r)}x.closePath();
  x.fillStyle=fill;x.fill();x.shadowBlur=0;x.lineJoin='round';x.lineWidth=Math.max(2,R*.12);x.strokeStyle='#e0a800';x.stroke();x.restore()}
function moon(t){const X=1120,Y=105;x.save();x.shadowColor='#fff3b0';x.shadowBlur=60;ell(X,Y,58,58,'#fff4c2');x.shadowBlur=0;
  ell(X-18,Y-14,10,10,'#f0dfa0');ell(X+20,Y+18,13,13,'#f0dfa0');ell(X+18,Y-22,6,6,'#f0dfa0');
  // sleepy face
  x.lineWidth=4;x.strokeStyle='#8a6a20';x.beginPath();x.arc(X-20,Y+2,8,.2,Math.PI-.2);x.moveTo(X+28,Y+2);x.arc(X+20,Y+2,8,.2,Math.PI-.2);x.stroke();
  x.beginPath();x.arc(X,Y+20,10,.3,Math.PI-.3);x.stroke();ell(X-34,Y+18,8,5,'rgba(255,150,150,.5)');ell(X+34,Y+18,8,5,'rgba(255,150,150,.5)');x.restore()}
function nightSky(t){
  const g=x.createLinearGradient(0,0,0,GY);g.addColorStop(0,'rgba(12,18,60,.92)');g.addColorStop(.7,'rgba(40,40,110,.78)');g.addColorStop(1,'rgba(30,50,80,.55)');
  x.fillStyle=g;x.fillRect(0,0,W,H);x.fillStyle='rgba(10,20,50,.45)';x.fillRect(0,GY-40,W,H);
  for(const [sx,sy,sr,ph] of SMALL){const a=.35+.35*Math.sin(t*2+ph);ell(sx,sy,sr,sr,`rgba(255,255,230,${a})`)}}
function bigStars(t){for(let i=0;i<10;i++){const [X,Y]=STARS[i];
  const lit=Math.max(seg(t,ST[i]-.1,ST[i]+.4),0);const rc=t>=101?seg(t,RECAP[i]-.05,RECAP[i]+.3):0;
  const base=t<ST[i]-.1?0:1;
  if(lit<=0&&t<ST[i]){ell(X,Y,4,4,'rgba(255,255,220,.6)');continue}
  const pop=t<ST[i]+1.6?backOut(lit):1;const tw=1+.06*Math.sin(t*3+i);
  const R=(27+(rc>0&&rc<1?10*Math.sin(rc*Math.PI):0))*pop*tw;
  star5(X,Y,R,'#ffe45c',20+ (t>=ST[i]&&t<ST[i]+1.8?20:0));
  // number label when just lit / recap
  const show=(t>=ST[i]&&t<ST[i]+1.8)?seg(t,ST[i],ST[i]+.3)*(1-seg(t,ST[i]+1.5,ST[i]+1.8)):0;
  const showR=(t>=RECAP[i]&&t<RECAP[i]+.9)?1-seg(t,RECAP[i]+.6,RECAP[i]+.9):0;
  const sv=Math.max(show,showR);if(sv>0){x.save();x.globalAlpha=sv;txt(NUMS[i],X,Y+58,46,'#fff','#3b2a80',9);txt(NUMS[i],X,Y+58,46,'#fff',null);x.restore()}}}
function counter(t){if(t<25.2||t>49)return;let n=0;for(let i=0;i<10;i++)if(t>=ST[i])n=i+1;const a=seg(t,25.2,25.6)*(1-seg(t,48.4,49));
  x.save();x.globalAlpha=a;rr(30,24,250,96,30);x.fillStyle='rgba(255,255,255,.92)';x.fill();x.lineWidth=6;x.strokeStyle='#ffc21f';x.stroke();
  star5(84,72,28,'#ffe45c',0);const pk=t>=ST[Math.max(0,n-1)]&&t<ST[Math.max(0,n-1)]+.4?1.2:1;x.translate(190,74);x.scale(pk,pk);txt(String(n),0,0,58,'#3b2a80',null,0,'900');x.restore()}
function shooting(t){if(t<50||t>52.4)return;const q=seg(t,50,51.6);const X=lerp(1250,560,q),Y=lerp(30,250,q);
  const g=x.createLinearGradient(X,Y,X+220,Y-70);g.addColorStop(0,'rgba(255,255,220,.95)');g.addColorStop(1,'rgba(255,255,220,0)');
  x.save();x.globalAlpha=1-seg(t,51.6,52.4);x.strokeStyle=g;x.lineWidth=7;x.lineCap='round';x.beginPath();x.moveTo(X,Y);x.lineTo(X+220,Y-70);x.stroke();star5(X,Y,16,'#fff8c0',30);x.restore()}
function fireflies(t){if(t<63)return;const a=seg(t,63,64.5)*(t>94?1-seg(t,94,96):1);
  for(let i=0;i<14;i++){const X=180+((i*97)%900)+Math.sin(t*.8+i)*40,Y=GY-60-((i*53)%230)+Math.cos(t*1.1+i*2)*25,b=.5+.5*Math.sin(t*4+i*1.7);
    x.save();x.globalAlpha=a*b;x.shadowColor='#d8ff5a';x.shadowBlur=18;ell(X,Y,6,6,'#eaff8a');x.restore()}}
function zzz(X,Y,t,col){for(let i=0;i<3;i++){const q=(t*.6+i/3)%1;x.save();x.globalAlpha=1-q;txt('Z',X+q*40+i*6,Y-q*90,24+q*20,col||'#fff','#3b2a80',5);x.restore()}}
function title(t){const p=seg(t,.3,1.1);x.save();x.translate(W/2,250);x.scale(backOut(p),backOut(p));x.rotate(Math.sin(t*2)*.03);
  txt('Thỏ Bông Tinh Nghịch',0,-40,84,'#ff5d8f','#fff',18);txt('Thỏ Bông Tinh Nghịch',0,-40,84,'#ff5d8f',null);
  rr(-360,30,720,70,35);x.fillStyle='#ffe45c';x.fill();x.lineWidth=6;x.strokeStyle='#3b2a80';x.stroke();txt('Tập 5: Cùng đếm sao trên trời',0,66,36,'#3b2a80',null,0,'900');x.restore()}

function draw(t){
  x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,W,H);
  x.drawImage(bg,0,0);
  tree();
  nightSky(t);moon(t);
  bigStars(t);shooting(t);
  const bx=path(t,BEARK),bw=moving(t,BEARK);
  const ux=path(t,BUNK),uhop=moving(t,BUNK)?(t*2.2)%1:0;
  const asleep=t>=84.6&&t<96.2, sitting=t>=22&&!(t>=109.8&&t<113);
  const yawn=t>=71&&t<76.4;
  const counting=t>=25.2&&t<45.4;
  // who points at the star being counted
  let cur=-1;for(let i=0;i<10;i++)if(t>=ST[i]&&t<ST[i]+1.6)cur=i;
  bear({X:bx,Y:GY+30,s:.95,face:1,walk:bw?(t*1.6)%1:0,mouth:talk(t,'bear'),blink:asleep?1:blinkAt(t,4.3,0),mood:'happy',sit:sitting,
    arm:(t>=60.4&&t<62.2)?.6+.3*Math.sin(t*7):(t>=109.8&&t<115?.6+.3*Math.sin(t*7):0),arm2:(cur>=0&&cur%2===1)||(t>=52.6&&t<55)?-.95:(t>=19&&t<21.4?.6+.3*Math.sin(t*7):0),nod:(t>=77.2&&t<80.8)?t:0});
  bunny({X:ux,Y:GY+20,s:1,face:-1,hop:uhop||((t>=10.8&&t<12.6)||(t>=50&&t<51.8)?(t*2)%1:0),mouth:yawn&&t>=71.4&&t<73.6?.9:talk(t,'bunny'),blink:asleep?1:(yawn?.6:blinkAt(t,3.7,.8)),t,
    sit:sitting,cheeks:(t>=56&&t<60)?.6:0,wave:(cur>=0&&cur%2===0)||(t>=10.8&&t<13.8)||(t>=68.4&&t<70)||t>=115?t:0,squint:(t>=56&&t<59.6)});
  if(t>=56&&t<62.4){for(let i=0;i<4;i++){const p=((t-56)*.5+i*.25)%1;heart((bx+ux)/2+Math.sin(i*2+t)*80,GY-250-p*140,.8+.4*Math.sin(p*3),`rgba(255,77,122,${(1-p)*.9})`)}}
  fireflies(t);
  if(asleep){zzz(ux-10,GY-200,t);zzz(bx+10,GY-260,t+.5)}
  counter(t);
  // "Ước" sparkle
  if(t>=56&&t<59.6){for(let i=0;i<6;i++){const q=((t-56)*.7+i/6)%1;star5(ux+Math.cos(i)*90,GY-180-q*120,8,'#fff8c0',10)}}
  if(t<6.6){x.save();x.globalAlpha=1-seg(t,6,6.6);x.fillStyle='rgba(0,0,0,.18)';x.fillRect(0,0,W,H);title(t);x.restore()}
  const lp=panel(t,96.2,102.2);if(lp>0){x.save();x.globalAlpha=lp;x.fillStyle='rgba(10,10,40,.5)';x.fillRect(0,0,W,H);x.translate(W/2,300);const s=.8+.2*backOut(seg(t,96.2,96.8));x.scale(s,s);
    rr(-500,-190,1000,380,40);x.fillStyle='#fffaf0';x.fill();x.lineWidth=10;x.strokeStyle='#ffc21f';x.stroke();
    txt('Bài học hôm nay',0,-120,50,'#e0447a',null);txt('Đi ngủ sớm giúp chúng ta',0,-35,44,'#3a2a22',null,0,'800');txt('khỏe mạnh và mau lớn!',0,25,48,'#3b2a80',null,0,'900');
    star5(0,120,30,"#ffe45c",0);x.restore()}
  if(t>=110.8){const p=backOut(seg(t,110.8,111.4));x.save();x.translate(W/2,330);x.scale(p,p);txt('Chúc các bạn ngủ ngon! 🌙',0,0,64,'#ffe45c','#3b2a80',14);x.restore()}
  if(t>=118){x.fillStyle=`rgba(0,0,0,${seg(t,118,120)})`;x.fillRect(0,0,W,H)}
  subtitle(t);
}
window.ready=(async()=>{await document.fonts.load('900 40px Montserrat');await document.fonts.load('800 40px Montserrat');buildBg();draw(0);return true})();
</script></body></html>
