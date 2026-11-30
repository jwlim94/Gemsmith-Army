
var calls=0;var ctxp=new Proxy({},{get:function(t,k){if(k in t)return t[k];return function(){calls++;return new Proxy({},{get:function(){return function(){}}})}},set:function(t,k,v){t[k]=v;return true}});
function el(){return {children:[],setAttribute(){},addEventListener(n,f){this['on'+n]=f},appendChild(c){this.children.push(c)},getContext(){return ctxp},clientWidth:960,width:0,height:0,textContent:''}}
var els={};global.document={getElementById:function(i){return els[i]||(els[i]=el())},createElement:el,body:{}};
global.getComputedStyle=function(){return {fontFamily:'sans'}};
var q=[];global.window={addEventListener(){},devicePixelRatio:1,matchMedia:function(){return {matches:false}}};global.requestAnimationFrame=function(f){q.push(f)};
(function(){
'use strict';
var D=Math.PI/180, OUT='#17110f';
var BUILDS={
  ruby:{label:'루비 공격',main:['#ff6a82','#e8103a','#e8103a','#ffca28','#e8103a','#8a2a36'],guard:['#cc8800','#e8103a','#ffd0d6','#e8103a','#cc8800'],glow:'#ff2e54',amt:1,accent:'#ff3c5c'},
  ice:{label:'다이아·사파이어',main:['#ffffff','#d8e8fa','#3c78ff','#d8e8fa','#3c78ff','#b8cce0'],guard:['#0a38c8','#d8e8fa','#f0f6ff','#d8e8fa','#0a38c8'],glow:'#9cc0ff',amt:1,accent:'#6c9cff'},
  mix:{label:'아무거나 섞음',main:['#2ede7e','#ffca28','#5a4270','#e8103a','#2edcd4','#ff8c1e'],guard:['#3c78ff','#84404a','#ffffff','#2ede7e','#ac5cff'],glow:'#ffffff',amt:.7,accent:'#2edcd4'},
  early:{label:'덜 채운 초반',main:['#474a52','#474a52','#474a52','#b88a20','#c8203c','#84404a'],guard:['#474a52','#c00a2c','#ff6a82','#474a52','#474a52'],glow:'#ff2e54',amt:.35,accent:'#a8404e'}
};
var WEAPONS={sword:{label:'검',anim:'swing',idle:{w:100}},axe:{label:'도끼',anim:'swing',idle:{w:104}},spear:{label:'창',anim:'thrust',idle:{w:112}},bow:{label:'활',anim:'shoot',idle:{fU:-55,fL:-15,w:72}}};
var ARMORS={plate:{label:'판금',base:'#aab4be',dark:'#6c7480',tint:.22},leather:{label:'가죽',base:'#8a5c36',dark:'#5a3a20',tint:.18},cloth:{label:'천',base:'#5c4c90',dark:'#3a2e62',tint:.25}};
var st={weapon:'sword',build:'ruby',armor:'plate',auto:true,slow:false,bones:false};
if(window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches) st.auto=false;

var IDLE={rx:0,bob:0,T:4,head:0,fU:-25,fL:-55,bU:15,bL:-10,lF:-6,lB:8,w:100,draw:0};
var ANIMS={
  swing:{dur:.75,hit:.30,keys:[[.22,{rx:-8,T:-10,head:-4,fU:-165,fL:-45,bU:40,bL:-20,lF:-2,lB:14,w:55}],[.30,{rx:20,T:16,head:6,fU:-72,fL:-8,bU:-30,bL:-30,lF:-22,lB:22,w:150},'lin'],[.38,{rx:22,T:20,head:8,fU:-28,fL:-4,bU:-40,bL:-30,lF:-22,lB:22,w:162}]]},
  thrust:{dur:.7,hit:.28,keys:[[.2,{rx:-10,T:-6,head:-2,fU:55,fL:-125,bU:-40,bL:-40,lF:0,lB:12,w:160}],[.28,{rx:26,T:14,head:5,fU:-78,fL:-6,bU:30,bL:-10,lF:-24,lB:24,w:174},'lin'],[.42,{rx:24,T:12,head:4,fU:-74,fL:-8,bU:28,bL:-10,lF:-22,lB:22,w:172}]]},
  shoot:{dur:1.0,hit:.55,keys:[[.25,{T:-2,fU:-92,fL:0,bU:-80,bL:-20,w:92,draw:0}],[.5,{T:-6,head:-2,fU:-92,fL:0,bU:-62,bL:-105,w:92,draw:1}],[.55,{T:-6,head:-2,fU:-92,fL:0,bU:-62,bL:-105,w:92,draw:1}],[.6,{T:-3,fU:-92,fL:0,bU:-50,bL:-80,w:92,draw:0},'lin']]}
};
function idlePose(){var p={},k;for(k in IDLE)p[k]=IDLE[k];var o=WEAPONS[st.weapon].idle;for(k in o)p[k]=o[k];return p;}
function ease(s){return s*s*(3-2*s);}
function poseAt(name,t){
  var a=ANIMS[name],base=idlePose(),ks=[[0,base]].concat(a.keys.map(function(k){var p={},q;for(q in base)p[q]=base[q];for(q in k[1])p[q]=k[1][q];return [k[0],p,k[2]];}),[[a.dur,base]]);
  for(var i=0;i<ks.length-1;i++){if(t<=ks[i+1][0]){var s=(t-ks[i][0])/(ks[i+1][0]-ks[i][0]);s=Math.max(0,Math.min(1,s));if(ks[i+1][2]!=='lin')s=ease(s);var o={},k;for(k in base)o[k]=ks[i][1][k]+(ks[i+1][1][k]-ks[i][1][k])*s;return o;}}
  return base;
}
function dir(deg){var a=deg*D;return [-Math.sin(a),Math.cos(a)];}
function add(p,v,l){return [p[0]+v[0]*l,p[1]+v[1]*l];}
function hexMix(a,b,t){var pa=parseInt(a.slice(1),16),pb=parseInt(b.slice(1),16),r=Math.round(((pa>>16)&255)*(1-t)+((pb>>16)&255)*t),g=Math.round(((pa>>8)&255)*(1-t)+((pb>>8)&255)*t),bl=Math.round((pa&255)*(1-t)+(pb&255)*t);return 'rgb('+r+','+g+','+bl+')';}

var GROUND=205, SX=128, DUMMY=292;
function fk(p,time){
  var breath=Math.sin(time*2.4)*1.1;
  var hip=[SX+p.rx,GROUND-30-p.bob-breath*.4];
  var up=[Math.sin(p.T*D),-Math.cos(p.T*D)];
  var sh=add(hip,up,36+breath*.5), neck=add(hip,up,42+breath*.6);
  var ha=(p.T+p.head)*D, headC=[neck[0]+Math.sin(ha)*20,neck[1]-Math.cos(ha)*20];
  var shF=[sh[0]+3,sh[1]], shB=[sh[0]-4,sh[1]+1];
  var elF=add(shF,dir(p.fU),17), haF=add(elF,dir(p.fU+p.fL),17);
  var elB=add(shB,dir(p.bU),17), haB=add(elB,dir(p.bU+p.bL),17);
  var hF=[hip[0]+5,hip[1]], hB=[hip[0]-5,hip[1]];
  var ftF=add(hF,dir(p.lF),30), ftB=add(hB,dir(p.lB),30);
  ftF[1]=GROUND; ftB[1]=GROUND;
  return {hip:hip,up:up,sh:sh,neck:neck,headC:headC,ha:ha,shF:shF,shB:shB,elF:elF,haF:haF,elB:elB,haB:haB,hF:hF,hB:hB,ftF:ftF,ftB:ftB,wA:(p.fU+p.fL+p.w)*D,T:p.T*D,draw:p.draw};
}
function wpt(j,x,y){var c=Math.cos(j.wA),s=Math.sin(j.wA);return [j.haF[0]+x*c-y*s,j.haF[1]+x*s+y*c];}

var cv=document.getElementById('cv'),ctx=cv.getContext('2d'),K=1;
function resize(){var dpr=Math.min(window.devicePixelRatio||1,2),w=cv.clientWidth||960;cv.width=Math.round(w*dpr);cv.height=Math.round(w*9/16*dpr);K=cv.width/436;}
window.addEventListener('resize',resize);

function limb(a,b,w,col){ctx.lineCap='round';ctx.strokeStyle=OUT;ctx.lineWidth=w+4;ctx.beginPath();ctx.moveTo(a[0],a[1]);ctx.lineTo(b[0],b[1]);ctx.stroke();ctx.strokeStyle=col;ctx.lineWidth=w;ctx.beginPath();ctx.moveTo(a[0],a[1]);ctx.lineTo(b[0],b[1]);ctx.stroke();}
function poly(pts){ctx.beginPath();ctx.moveTo(pts[0][0],pts[0][1]);for(var i=1;i<pts.length;i++)ctx.lineTo(pts[i][0],pts[i][1]);ctx.closePath();}
function grad(x0,y0,x1,y1,cols){var g=ctx.createLinearGradient(x0,y0,x1,y1);for(var i=0;i<cols.length;i++)g.addColorStop(i/(cols.length-1),cols[i]);return g;}
function gemShape(pts,fill,b,split){
  ctx.save();ctx.shadowColor=b.glow;ctx.shadowBlur=16*b.amt*K;poly(pts);ctx.fillStyle=fill;ctx.fill();ctx.restore();
  ctx.save();poly(pts);ctx.clip();
  if(split==='v'){ctx.fillStyle='rgba(0,0,0,.26)';ctx.fillRect(0,-200,60,400);ctx.fillStyle='rgba(255,255,255,.14)';ctx.fillRect(-60,-200,60,400);ctx.fillStyle='rgba(255,255,255,.6)';ctx.fillRect(-.5,-200,1,400);}
  else{ctx.fillStyle='rgba(0,0,0,.24)';ctx.fillRect(-80,split,160,60);ctx.fillStyle='rgba(255,255,255,.16)';ctx.fillRect(-80,split-60,160,60);}
  ctx.restore();
  poly(pts);ctx.strokeStyle=OUT;ctx.lineWidth=1.6;ctx.lineJoin='round';ctx.stroke();
}
function box(x,y,w,h,col){ctx.fillStyle=col;ctx.strokeStyle=OUT;ctx.lineWidth=1.6;ctx.beginPath();ctx.rect(x,y,w,h);ctx.fill();ctx.stroke();}
function drawWeapon(j,b){
  ctx.save();ctx.translate(j.haF[0],j.haF[1]);ctx.rotate(j.wA);
  var w=st.weapon, wood=hexMix('#6b4a2e',b.main[5],.25);
  if(w==='sword'){
    box(-2.5,-6,5,22,wood);
    gemShape([[0,15],[5,20],[0,25],[-5,20]],b.main[5],b,20);
    gemShape([[-24,-10],[-20,-14],[20,-14],[24,-10],[20,-6],[-20,-6]],grad(-24,0,24,0,b.guard),b,-10);
    gemShape([[-7,-14],[7,-14],[7,-86],[0,-102],[-7,-86]],grad(0,-102,0,-14,b.main),b,'v');
  }else if(w==='axe'){
    box(-2.5,-86,5,112,wood);
    gemShape([[-3,-82],[-14,-75],[-3,-68]],b.main[3],b,-75);
    gemShape([[3,-90],[26,-100],[37,-75],[26,-50],[3,-60]],grad(0,-100,0,-50,b.main.slice(0,4)),b,-75);
  }else if(w==='spear'){
    box(-2,-98,4,142,wood);
    box(-4,-100,8,6,b.guard[2]);
    gemShape([[0,-134],[8,-108],[0,-96],[-8,-108]],grad(0,-134,0,-96,b.main.slice(0,3)),b,'v');
  }else{
    var pull=j.draw*22;
    ctx.strokeStyle='rgba(240,232,220,.9)';ctx.lineWidth=1;ctx.beginPath();ctx.moveTo(0,-46);ctx.lineTo(-pull,0);ctx.lineTo(0,46);ctx.stroke();
    if(j.draw>.02){ctx.strokeStyle=b.accent;ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(-pull,0);ctx.lineTo(-pull+44,0);ctx.stroke();gemShape([[-pull+52,0],[-pull+42,-4],[-pull+42,4]],b.main[0],b,0);}
    ctx.lineCap='round';ctx.strokeStyle=OUT;ctx.lineWidth=9;ctx.beginPath();ctx.moveTo(0,-46);ctx.quadraticCurveTo(30,0,0,46);ctx.stroke();
    ctx.save();ctx.shadowColor=b.glow;ctx.shadowBlur=14*b.amt*K;ctx.strokeStyle=grad(0,-46,0,46,b.main);ctx.lineWidth=5.5;ctx.beginPath();ctx.moveTo(0,-46);ctx.quadraticCurveTo(30,0,0,46);ctx.stroke();ctx.restore();
    ctx.strokeStyle='rgba(255,255,255,.35)';ctx.lineWidth=1.2;ctx.beginPath();ctx.moveTo(1,-44);ctx.quadraticCurveTo(29,0,1,44);ctx.stroke();
  }
  ctx.restore();
}
function drawSoldier(j,b){
  var ar=ARMORS[st.armor], body=hexMix(ar.base,b.accent,ar.tint), dark=hexMix(ar.dark,b.accent,ar.tint), skin='#e2b48c', sleeve=st.armor==='plate'?dark:body;
  limb(j.shB,j.elB,7,hexMix(sleeve,'#000000',.25));limb(j.elB,j.haB,6.5,hexMix(skin,'#000000',.2));
  limb(j.hB,j.ftB,8,'#2c2422');limb(j.hF,j.ftF,8,'#3a302c');
  box(j.ftB[0]-5,GROUND-5,13,5,dark);box(j.ftF[0]-5,GROUND-5,13,5,dark);
  ctx.save();ctx.translate(j.hip[0],j.hip[1]);ctx.rotate(j.T);
  ctx.fillStyle=body;ctx.strokeStyle=OUT;ctx.lineWidth=2;ctx.beginPath();
  var skirt=st.armor==='cloth'?12:2;ctx.moveTo(-15,-40);ctx.quadraticCurveTo(0,-46,15,-40);ctx.lineTo(16,skirt);ctx.lineTo(-16,skirt);ctx.closePath();ctx.fill();ctx.stroke();
  ctx.fillStyle='rgba(0,0,0,.2)';ctx.fillRect(4,-40,11,40+skirt-1);
  ctx.fillStyle=dark;ctx.fillRect(-15,-6,30,5);
  ctx.save();ctx.shadowColor=b.glow;ctx.shadowBlur=8*b.amt*K;ctx.fillStyle=b.guard[2];ctx.beginPath();ctx.moveTo(2,-30);ctx.lineTo(8,-23);ctx.lineTo(2,-16);ctx.lineTo(-4,-23);ctx.closePath();ctx.fill();ctx.restore();
  ctx.strokeStyle=OUT;ctx.lineWidth=1.2;ctx.beginPath();ctx.moveTo(2,-30);ctx.lineTo(8,-23);ctx.lineTo(2,-16);ctx.lineTo(-4,-23);ctx.closePath();ctx.stroke();
  if(st.armor==='plate'){ctx.fillStyle=hexMix('#d8dee4',b.accent,.2);ctx.beginPath();ctx.arc(2,-37,8,Math.PI,0);ctx.closePath();ctx.fill();ctx.stroke();}
  ctx.restore();
  ctx.save();ctx.translate(j.headC[0],j.headC[1]);ctx.rotate(j.ha);
  ctx.fillStyle=skin;ctx.strokeStyle=OUT;ctx.lineWidth=2;ctx.beginPath();ctx.arc(0,0,20,0,Math.PI*2);ctx.fill();ctx.stroke();
  ctx.fillStyle=OUT;ctx.fillRect(8,-3,3.5,6.5);ctx.fillRect(15,-3,2.5,6);
  ctx.strokeStyle=OUT;ctx.lineWidth=2;
  if(st.armor==='plate'){
    ctx.fillStyle=body;ctx.beginPath();ctx.arc(0,0,22,Math.PI*.97,Math.PI*2.03);ctx.lineTo(22,-2);ctx.lineTo(-22,-2);ctx.closePath();ctx.fill();ctx.stroke();
    ctx.fillStyle=dark;ctx.fillRect(-22,-7,44,5);ctx.strokeRect(-22,-7,44,5);
    ctx.save();ctx.shadowColor=b.glow;ctx.shadowBlur=8*b.amt*K;ctx.fillStyle=b.main[1];ctx.beginPath();ctx.moveTo(-8,-21);ctx.quadraticCurveTo(-16,-36,2,-32);ctx.lineTo(4,-22);ctx.closePath();ctx.fill();ctx.restore();ctx.stroke();
  }else if(st.armor==='leather'){
    ctx.fillStyle=body;ctx.beginPath();ctx.arc(0,0,21.5,Math.PI*1.02,Math.PI*1.98);ctx.closePath();ctx.fill();ctx.stroke();
    ctx.fillStyle=b.main[1];ctx.fillRect(-20,-8,40,4);ctx.strokeRect(-20,-8,40,4);
  }else{
    ctx.fillStyle=body;ctx.beginPath();ctx.moveTo(9,-20);ctx.quadraticCurveTo(-6,-40,-30,-16);ctx.quadraticCurveTo(-28,14,-12,20);ctx.quadraticCurveTo(-18,0,-8,-12);ctx.quadraticCurveTo(0,-18,9,-20);ctx.closePath();ctx.fill();ctx.stroke();
    ctx.strokeStyle=b.main[1];ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(8,-19);ctx.quadraticCurveTo(-2,-18,-9,-11);ctx.stroke();
  }
  ctx.restore();
  drawWeapon(j,b);
  limb(j.shF,j.elF,7.5,sleeve);limb(j.elF,j.haF,7,skin);
  if(st.armor==='plate'){ctx.fillStyle=hexMix('#d8dee4',b.accent,.2);ctx.strokeStyle=OUT;ctx.lineWidth=2;ctx.beginPath();ctx.arc(j.shF[0],j.shF[1],7,0,Math.PI*2);ctx.fill();ctx.stroke();}
  ctx.fillStyle=skin;ctx.strokeStyle=OUT;ctx.lineWidth=1.8;ctx.beginPath();ctx.arc(j.haF[0],j.haF[1],4.6,0,Math.PI*2);ctx.fill();ctx.stroke();
}
function drawBones(j){
  ctx.strokeStyle='#58e0ff';ctx.fillStyle='#58e0ff';ctx.lineWidth=1.4;
  var segs=[[j.hip,j.neck],[j.neck,j.headC],[j.shF,j.elF],[j.elF,j.haF],[j.shB,j.elB],[j.elB,j.haB],[j.hF,j.ftF],[j.hB,j.ftB]];
  segs.forEach(function(s){ctx.beginPath();ctx.moveTo(s[0][0],s[0][1]);ctx.lineTo(s[1][0],s[1][1]);ctx.stroke();});
  [j.hip,j.neck,j.headC,j.shF,j.elF,j.shB,j.elB,j.haB,j.ftF,j.ftB].forEach(function(p){ctx.beginPath();ctx.arc(p[0],p[1],2.2,0,7);ctx.fill();});
  ctx.strokeStyle='#ffd24a';ctx.lineWidth=1.6;ctx.beginPath();ctx.arc(j.haF[0],j.haF[1],7,0,7);ctx.stroke();
  var t=wpt(j,0,-40);ctx.setLineDash([3,3]);ctx.beginPath();ctx.moveTo(j.haF[0],j.haF[1]);ctx.lineTo(t[0],t[1]);ctx.stroke();ctx.setLineDash([]);
  ctx.fillStyle='#ffd24a';ctx.font='700 8px '+getComputedStyle(document.body).fontFamily;ctx.fillText('무기 자리',j.haF[0]+10,j.haF[1]+16);
}
var dummy={wob:0,t:0,flash:0};
function drawDummy(b){
  var a=dummy.wob*Math.sin(dummy.t*26)*.16;
  ctx.save();ctx.translate(DUMMY,GROUND);ctx.rotate(a);
  box(-3,-70,6,70,'#5a4028');box(-22,-52,44,5,'#5a4028');
  ctx.fillStyle='#c8a868';ctx.strokeStyle=OUT;ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(-13,-58);ctx.lineTo(13,-58);ctx.lineTo(15,-16);ctx.lineTo(-15,-16);ctx.closePath();ctx.fill();ctx.stroke();
  ctx.beginPath();ctx.arc(0,-74,13,0,7);ctx.fill();ctx.stroke();
  ctx.strokeStyle='#8a6c3a';ctx.lineWidth=1.2;ctx.beginPath();ctx.moveTo(-10,-44);ctx.lineTo(10,-40);ctx.moveTo(-11,-30);ctx.lineTo(11,-28);ctx.moveTo(-5,-76);ctx.lineTo(-1,-72);ctx.moveTo(-1,-76);ctx.lineTo(-5,-72);ctx.moveTo(3,-76);ctx.lineTo(7,-72);ctx.moveTo(7,-76);ctx.lineTo(3,-72);ctx.stroke();
  if(dummy.flash>0){ctx.globalAlpha=Math.min(1,dummy.flash*8);ctx.fillStyle='#fff';ctx.beginPath();ctx.moveTo(-13,-58);ctx.lineTo(13,-58);ctx.lineTo(15,-16);ctx.lineTo(-15,-16);ctx.closePath();ctx.fill();ctx.beginPath();ctx.arc(0,-74,13,0,7);ctx.fill();ctx.globalAlpha=1;}
  ctx.restore();
}
var anim=null,animT=0,idleFor=0,time=0,freeze=0,shake=0,fired=false,trail=[],nums=[],sparks=[],arrow=null;
function attack(){if(anim)return;anim=WEAPONS[st.weapon].anim;animT=0;fired=false;trail=[];}
function hit(){
  var b=BUILDS[st.build],crit=Math.random()<.3,d=Math.round((crit?210:95)+Math.random()*50);
  nums.push({x:DUMMY-6+Math.random()*14,y:GROUND-92,t:0,txt:d+(crit?'!':''),crit:crit});
  dummy.wob=1;dummy.t=0;dummy.flash=.12;freeze=crit?.11:.07;shake=crit?6:3.5;
  for(var i=0;i<12;i++){var an=-Math.PI*.5+(Math.random()-.5)*2.4,sp=60+Math.random()*120;sparks.push({x:DUMMY-10,y:GROUND-50+Math.random()*20,vx:Math.cos(an)*sp,vy:Math.sin(an)*sp,t:0,c:i%3?b.accent:'#ffffff'});}
}
var last=0;
function frame(now){
  var real=Math.min(.05,(now-last)/1000||0);last=now;
  var dt=real*(st.slow?.22:1);
  if(freeze>0){freeze-=real*(st.slow?.4:1);dt=0;}
  time+=dt;
  var b=BUILDS[st.build],pose;
  if(anim){
    animT+=dt;var a=ANIMS[anim];
    if(!fired&&animT>=a.hit){fired=true;if(anim==='shoot'){var j0=fk(poseAt(anim,animT),time);arrow={x:j0.haF[0]+20,y:j0.haF[1],t:0};}else hit();}
    if(animT>=a.dur){anim=null;idleFor=0;pose=idlePose();}else pose=poseAt(anim,animT);
  }else{pose=idlePose();idleFor+=dt;if(st.auto&&idleFor>.7)attack();}
  var j=fk(pose,time);
  if(anim==='swing'&&animT>.2&&animT<.42){var tipL=st.weapon==='axe'?[24,-96]:[0,-102];trail.push({a:wpt(j,tipL[0],tipL[1]),b:wpt(j,0,-34),t:0});}
  trail.forEach(function(s){s.t+=dt;});trail=trail.filter(function(s){return s.t<.16;});
  if(arrow){arrow.t+=dt;arrow.x+=dt*760;if(arrow.x>=DUMMY-14){arrow=null;hit();}}
  dummy.t+=dt;dummy.wob*=Math.pow(.02,dt);dummy.flash-=dt;shake*=Math.pow(.001,real);
  nums.forEach(function(n){n.t+=dt;});nums=nums.filter(function(n){return n.t<.9;});
  sparks.forEach(function(s){s.t+=dt;s.x+=s.vx*dt;s.y+=s.vy*dt;s.vy+=420*dt;});sparks=sparks.filter(function(s){return s.t<.45;});

  ctx.setTransform(1,0,0,1,0,0);ctx.fillStyle='#0f0c0d';ctx.fillRect(0,0,cv.width,cv.height);
  var sx=(Math.random()-.5)*shake,sy=(Math.random()-.5)*shake;
  ctx.setTransform(K,0,0,K,sx*K,sy*K);
  var gg=ctx.createRadialGradient(210,GROUND-60,10,210,GROUND-60,230);gg.addColorStop(0,'#2a2024');gg.addColorStop(1,'#0f0c0d');ctx.fillStyle=gg;ctx.fillRect(-10,-10,460,GROUND+10);
  ctx.fillStyle='#231b1d';ctx.fillRect(-10,GROUND,460,60);ctx.fillStyle='#3a2f33';ctx.fillRect(-10,GROUND,460,1.5);
  ctx.fillStyle='rgba(0,0,0,.35)';ctx.beginPath();ctx.ellipse(SX+pose.rx,GROUND+3,24,4,0,0,7);ctx.fill();ctx.beginPath();ctx.ellipse(DUMMY,GROUND+3,18,3.5,0,0,7);ctx.fill();
  drawDummy(b);
  for(var i=1;i<trail.length;i++){var p=trail[i-1],q=trail[i];ctx.globalAlpha=.55*(1-q.t/.16);ctx.fillStyle=b.accent;ctx.beginPath();ctx.moveTo(p.a[0],p.a[1]);ctx.lineTo(q.a[0],q.a[1]);ctx.lineTo(q.b[0],q.b[1]);ctx.lineTo(p.b[0],p.b[1]);ctx.closePath();ctx.fill();ctx.globalAlpha=.8*(1-q.t/.16);ctx.strokeStyle='#fff';ctx.lineWidth=1.5;ctx.beginPath();ctx.moveTo(p.a[0],p.a[1]);ctx.lineTo(q.a[0],q.a[1]);ctx.stroke();}
  ctx.globalAlpha=1;
  if(anim==='thrust'&&animT>.26&&animT<.38){var t0=wpt(j,0,-134);ctx.globalAlpha=1-(animT-.26)/.12;ctx.strokeStyle=b.accent;ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(t0[0]-46,t0[1]);ctx.lineTo(t0[0]+6,t0[1]);ctx.stroke();ctx.globalAlpha=1;}
  drawSoldier(j,b);
  if(arrow){ctx.save();ctx.shadowColor=b.glow;ctx.shadowBlur=10*K;ctx.strokeStyle=b.accent;ctx.lineWidth=2.4;ctx.beginPath();ctx.moveTo(arrow.x-34,arrow.y);ctx.lineTo(arrow.x,arrow.y);ctx.stroke();ctx.fillStyle=b.main[0];ctx.beginPath();ctx.moveTo(arrow.x+8,arrow.y);ctx.lineTo(arrow.x-2,arrow.y-4);ctx.lineTo(arrow.x-2,arrow.y+4);ctx.closePath();ctx.fill();ctx.restore();}
  sparks.forEach(function(s){ctx.globalAlpha=1-s.t/.45;ctx.fillStyle=s.c;ctx.fillRect(s.x-1.5,s.y-1.5,3,3);});ctx.globalAlpha=1;
  nums.forEach(function(n){var k=n.t/.9;ctx.globalAlpha=k<.7?1:1-(k-.7)/.3;ctx.font='700 '+(n.crit?17:12)+'px '+getComputedStyle(document.body).fontFamily;ctx.textAlign='center';ctx.lineWidth=3;ctx.strokeStyle=OUT;ctx.strokeText(n.txt,n.x,n.y-k*26);ctx.fillStyle=n.crit?'#ffd24a':'#ffffff';ctx.fillText(n.txt,n.x,n.y-k*26);});ctx.globalAlpha=1;ctx.textAlign='left';
  if(st.bones)drawBones(j);
  requestAnimationFrame(frame);
}
function group(id,items,key){
  var el=document.getElementById(id);
  Object.keys(items).forEach(function(k){var bt=document.createElement('button');bt.type='button';bt.textContent=items[k].label;bt.setAttribute('aria-pressed',String(st[key]===k));
    bt.addEventListener('click',function(){st[key]=k;Array.prototype.forEach.call(el.children,function(c){c.setAttribute('aria-pressed','false');});bt.setAttribute('aria-pressed','true');if(key==='weapon'){anim=null;arrow=null;trail=[];idleFor=.4;}});
    el.appendChild(bt);});
}
group('g-weapon',WEAPONS,'weapon');group('g-build',BUILDS,'build');group('g-armor',ARMORS,'armor');
function toggle(id,key){var el=document.getElementById(id);el.setAttribute('aria-pressed',String(st[key]));el.addEventListener('click',function(){st[key]=!st[key];el.setAttribute('aria-pressed',String(st[key]));});}
toggle('b-auto','auto');toggle('b-slow','slow');toggle('b-bones','bones');
document.getElementById('b-attack').addEventListener('click',attack);
resize();requestAnimationFrame(function(t){last=t;requestAnimationFrame(frame);});
})();

var t=0;for(var i=0;i<600;i++){var f=q.shift();if(!f)break;t+=16;f(t);
 if(i===100){els['g-weapon'].children[1].onclick();} if(i===220){els['g-weapon'].children[2].onclick();els['g-armor'].children[2].onclick();} if(i===340){els['g-weapon'].children[3].onclick();els['g-armor'].children[1].onclick();els['b-bones'].onclick();}}
console.log('frames ok, ctx calls',calls);
