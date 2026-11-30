// ---- pixbypix prototype core (pure logic, shared by UI and tests) ----
const GEMS = {
  ruby:    {name:'루비',     col:'#e2324a', w:'공격력 +5',        a:'가시 +4 (때린 적에게 피해)'},
  topaz:   {name:'토파즈',   col:'#ffc834', w:'공격 속도 +10%',   a:'회피 +8%'},
  emerald: {name:'에메랄드', col:'#2cbe70', w:'흡혈 +5%',         a:'체력 +50'},
  diamond: {name:'다이아',   col:'#d6ecff', w:'관통 +4 (방어·보호막 무시)', a:'방어력 +6'},
  amber:   {name:'호박',     col:'#ff8e2c', w:'화상 초당 +3 (보호막 무시)',     a:'반격 화상 +3'},
};
const TIER = {common:{m:1, name:'일반'}, rare:{m:1.6, name:'희귀'}};
const BASE = {hp:160, atk:10, spd:1, def:0, pierce:0, crit:.05, evade:0, steal:0, burn:0, thorns:0, burnBack:0};

function calcStats(build){
  const s = Object.assign({}, BASE);
  for (const g of build.sword) if (g){ const m = TIER[g.t].m;
    if (g.k==='ruby') s.atk += 5*m; if (g.k==='topaz') s.spd += .10*m; if (g.k==='emerald') s.steal += .05*m;
    if (g.k==='diamond') s.pierce += 4*m; if (g.k==='amber') s.burn += 3*m; }
  for (const g of build.helm) if (g){ const m = TIER[g.t].m;
    if (g.k==='ruby') s.thorns += 4*m; if (g.k==='topaz') s.evade += .08*m; if (g.k==='emerald') s.hp += 50*m;
    if (g.k==='diamond') s.def += 6*m; if (g.k==='amber') s.burnBack += 3*m; }
  s.evade = Math.min(.6, s.evade);
  return s;
}

const ENEMY = {
  grub:   {name:'원석 벌레',   hp:55,  atk:7,  spd:.8,  def:0, range:86, size:.7},
  lizard: {name:'용암 도마뱀', hp:190, atk:34, spd:.5,  def:0, range:98, size:1},
  golem:  {name:'불 골렘',     hp:1300, atk:46, spd:.45, def:2, range:128, size:1.7, boss:true, slam:3},
  turtle: {name:'수정 거북',   hp:150, atk:15, spd:.7,  def:3, range:94, size:1, shield:200, regen:2.0},
  knight: {name:'수정 기사',   hp:800, atk:26, spd:.7,  def:5, range:128, size:1.7, boss:true, shield:340, regen:3.0},
};

function rng32(a){ return function(){ a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a);
  t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }

function makeBattle(soldiers, enemyKeys, seed){
  const B = {t:0, units:[], ev:[], done:false, win:false, rnd:rng32(seed||1), lost:0};
  soldiers.forEach((s, i) => { const st = calcStats(s.build);
    B.units.push({side:0, idx:i, ref:s, x:230 - i*80, y:(i - (soldiers.length-1)/2)*36, hp:st.hp, maxhp:st.hp, st, cd:.3 + i*.15, alive:true,
      shield:0, maxShield:0, burnT:0, burnD:0, n:0, swing:0, flash:0, range:100, speed:130, size:1}); });
  enemyKeys.forEach((k, i) => { const e = ENEMY[k];
    B.units.push({side:1, idx:i, type:k, x:720 + i*78, y:(i - (enemyKeys.length-1)/2)*36, hp:e.hp, maxhp:e.hp,
      st:Object.assign({}, BASE, {hp:e.hp, atk:e.atk, spd:e.spd, def:e.def, crit:0}), cd:.6 + i*.2, alive:true,
      shield:e.shield||0, maxShield:e.shield||0, regen:e.regen||0, shT:0, burnT:0, burnD:0, n:0, swing:0, flash:0,
      range:e.range, speed:70, size:e.size, boss:!!e.boss, slam:e.slam||0}); });
  return B;
}

function hurt(B, u, dmg, kind){
  if (!u.alive || dmg <= 0) return 0;
  u.hp -= dmg; u.flash = .12;
  B.ev.push({e:'dmg', u, v:Math.round(dmg), kind});
  if (u.hp <= 0){ u.hp = 0; u.alive = false; if (u.side === 0) B.lost++; B.ev.push({e:'die', u}); }
  return dmg;
}

function strike(B, a, t, mult){
  if (!t.alive) return;
  if (B.rnd() < t.st.evade){ B.ev.push({e:'miss', u:t}); return; }
  const crit = B.rnd() < a.st.crit;
  let raw = a.st.atk * (mult||1) * (crit ? 1.8 : 1);
  let d = Math.max(1, raw - Math.max(0, t.st.def - a.st.pierce));
  let toHp = d;
  if (t.shield > 0){
    const through = d * Math.min(1, a.st.pierce * 0.06);
    const rest = d - through;
    const absorbed = Math.min(t.shield, rest);
    t.shield -= absorbed;
    toHp = through + (rest - absorbed);
    B.ev.push({e: t.shield <= 0 ? 'shieldbreak' : 'block', u:t, v:Math.round(absorbed)});
  }
  const dealt = hurt(B, t, toHp, crit ? 'crit' : 'hit');
  if (a.st.steal > 0 && dealt > 0 && a.alive){ a.hp = Math.min(a.maxhp, a.hp + dealt * a.st.steal); }
  if (a.st.burn > 0){ t.burnBy = t.burnBy || {}; t.burnBy[a.side + '_' + a.idx] = a.st.burn; t.burnD = Object.values(t.burnBy).reduce((x, y) => x + y, 0); t.burnT = 3; }
  if (t.st.thorns > 0) hurt(B, a, t.st.thorns, 'thorn');
  if (t.st.burnBack > 0){ a.burnBy = a.burnBy || {}; a.burnBy[t.side + '_' + t.idx] = t.st.burnBack; a.burnD = Object.values(a.burnBy).reduce((x, y) => x + y, 0); a.burnT = 3; }
}

function stepBattle(B, dt){
  if (B.done) return;
  B.t += dt;
  for (const u of B.units){
    if (!u.alive) continue;
    u.swing = Math.max(0, u.swing - dt); u.flash = Math.max(0, u.flash - dt);
    if (u.burnT > 0){ u.burnT -= dt; if (u.burnT <= 0){ u.burnBy = {}; } u.burnAcc = (u.burnAcc||0) + dt;
      if (u.burnAcc >= .5){ u.burnAcc -= .5; hurt(B, u, u.burnD * .5, 'burn'); } if (!u.alive) continue; }
    if (u.maxShield > 0){ u.shT += dt;
      if (u.shT >= u.regen){ u.shield = u.maxShield; u.shT = 0; B.ev.push({e:'shieldup', u}); } }
    let tg = null, best = 1e9;
    for (const o of B.units) if (o.alive && o.side !== u.side){ const dx = Math.abs(o.x - u.x); if (dx < best){ best = dx; tg = o; } }
    if (!tg) continue;
    u.cd -= dt;
    if (best > u.range){ u.x += (tg.x > u.x ? 1 : -1) * u.speed * dt; u.moving = true; }
    else { u.moving = false;
      if (u.cd <= 0){ u.cd = 1 / u.st.spd; u.n++; u.swing = .28;
        if (u.slam && u.n % u.slam === 0){ B.ev.push({e:'slam', u});
          for (const o of B.units) if (o.alive && o.side !== u.side) strike(B, u, o, .75); }
        else { B.ev.push({e:'swing', u}); strike(B, u, tg, 1); } } }
  }
  const a0 = B.units.some(u => u.alive && u.side === 0), a1 = B.units.some(u => u.alive && u.side === 1);
  if (!a0 || !a1 || B.t > 90){ B.done = true; B.win = a0 && !a1; }
}

if (typeof module !== 'undefined') module.exports = {GEMS, TIER, ENEMY, calcStats, makeBattle, stepBattle};
