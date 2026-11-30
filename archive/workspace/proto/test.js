const C=require('./core.js');
const g=(k,t='common')=>({k,t});
function run(soldiers,enemies){let w=0,lost=0,T=0;for(let s=1;s<=40;s++){const B=C.makeBattle(soldiers,enemies,s*7);while(!B.done)C.stepBattle(B,1/30);w+=B.win;lost+=B.lost;T+=B.t;}return `win ${w}/40 lost/run ${(lost/40).toFixed(1)} t ${(T/40).toFixed(0)}s`;}
const S=(sw,he=[])=>({build:{sword:[...sw,...Array(8).fill(null)].slice(0,8),helm:[...he,null,null].slice(0,2)}});
const R=g('ruby'),T=g('topaz'),E=g('emerald'),D=g('diamond'),A=g('amber');
console.log('gate 1 soldier 5 gems', run([S([R,R,T,E,D])],['grub','grub','grub']));
console.log('side 1 soldier 8', run([S([R,R,R,T,T,E,D,A])],['grub','grub','grub','grub']));
console.log('r1 2sold no helm', run([S([R,R,R,T,T,E,D,A]),S([R,R,E,T])],['lizard','lizard']));
console.log('r2 2sold no helm', run([S([R,R,R,T,T,E,D,A]),S([R,R,E,T,R,T,E,R])],['lizard','lizard','lizard']));
console.log('r2 2sold helm DD/DE', run([S([R,R,R,T,T,E,A,R],[D,D]),S([R,R,E,T,R,T,E,R],[D,E])],['lizard','lizard','lizard']));
console.log('golem 2sold helm', run([S([R,R,R,T,T,E,A,R],[D,D]),S([R,R,E,T,R,T,E,R],[D,E])],['golem']));
const RR=g('ruby','rare');
console.log('golem 2sold helm + rare', run([S([RR,R,R,T,T,E,A,R],[D,D]),S([R,R,E,T,R,T,E,A],[D,E])],['golem']));
console.log('d1 3sold ruby builds', run([S([RR,R,R,T,T,E,A,R],[D,D]),S([R,R,E,T,R,T,E,A],[D,E]),S([R,R,R,T,T,E,A,R],[E,E])],['turtle','turtle','turtle']));
console.log('d1 3sold diamond swords', run([S([D,D,D,T,T,E,R,R],[D,D]),S([D,D,E,T,R,T,D,R],[D,E]),S([D,D,R,T,T,E,D,R],[E,E])],['turtle','turtle','turtle']));
console.log('knight 3sold ruby builds', run([S([RR,R,R,T,T,E,A,R],[D,D]),S([R,R,E,T,R,T,E,A],[D,E]),S([R,R,R,T,T,E,A,R],[E,E])],['knight','turtle']));
const DR=g('diamond','rare');
console.log('knight 3sold diamond', run([S([DR,D,D,T,T,E,R,R],[D,D]),S([D,D,E,T,R,T,D,R],[D,E]),S([DR,D,R,T,T,E,D,R],[E,E])],['knight','turtle']));
console.log('knight 3sold burn', run([S([A,A,A,T,T,E,A,R],[D,D]),S([A,A,E,T,R,T,A,R],[D,E]),S([A,A,R,T,T,E,A,R],[E,E])],['knight','turtle']));
