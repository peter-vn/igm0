/* ===== IGM Rework module: per-dungeon difficulty scaling and small helpers ===== */
var __MF=1,__DF=1,__EF=1;
function __main(u){let w=u.def.weaponType;return w==="type_sword"?"con":w==="type_staff"?"int":"dex"}
/* The data file carries D.rw = {mf:{areaId:x}, ef:{areaId:x}}: monster HP/damage factor and experience factor of each area at its place in the new order. */
function __setScale(a){let r=D.rw??{};__MF=r.mf?.[a.id]??1,__DF=r.df?.[a.id]??__MF,__EF=r.ef?.[a.id]??1}
function __scaleDef(def){return __MF===1&&__DF===1&&__EF===1?def:{...def,hp:Math.max(1,Math.round(def.hp*__MF)),minDamage:Math.round((def.minDamage??0)*__DF),maxDamage:Math.round((def.maxDamage??0)*__DF),exp:Math.round((def.exp??0)*__EF)}}
var itemTypeLabel=it=>{let k=it.type==="weapon"?it.weaponKind&&"type_"+it.weaponKind:it.type==="armor"?it.armorKind&&"type_armor_"+it.armorKind:"";return k&&D.strings[k]||String(it.type).toUpperCase()};
function __collegeMigrate(g,sq){let Q=g.quests,H=sq?.hero;if(!H||!Object.keys(H).length)return;for(let h of Object.values(H)){let l=Q.lp[h.doc];l&&(h.level>l.level||h.level===l.level&&h.progress>l.progress)&&(l.level=Math.min(MAX_LP,h.level),l.progress=h.level>=MAX_LP?0:h.progress)}Q.hero={};if(DOCTRINES.every(d=>!(Q.lists[d]??[]).length)){let k=Q.kings;Q.extract(g.advs,g.difficulty()),Q.kings=k}}

function __lootRec(id){let g=ctx.game,it=D.items[id];if(!it||!known(id))return"";let sp=x=>`<span class="itile sm">${sprite(D.items[x.item]?.image,D.items[x.item]?.name)}<i>${x.n}</i></span>`,row=(ings,plus)=>ings.map(sp).join(plus?'<span class="pl">+</span>':""),all=Object.values(D.recipes).filter(r=>g.recipeKnown(r)),from=all.filter(r=>r.result===id),into=all.filter(r=>r.ingredients.some(x=>x.item===id)),blk=(t,rs)=>rs.length?`<h4>${esc(t)}</h4>`+rs.map(r=>`<div class="rrow">${row(r.ingredients,!0)}<span class="ar"></span>${row([{item:r.result,n:1}])}</div>`).join(""):"";return blk(S2("builds_from"),from)+blk(S2("builds_into"),into)}

/* Doctrine: opens when a hero has reached level 50 and been promoted into tier 6 (level back to 1), or has ascended.
   Points: +1 for every 15 levels above level 50, counting every tier (an ascended hero counts its earlier 90 levels). */
var DOC_FIRST=50,DOC_STEP=15;
function __docOK(a){return!!a&&(!!a.ascended||(a.def?.tier!=null&&a.def.maxLevel>DOC_FIRST))}
function __absLv(a){let t=a.def?.tier;if(t==null)return 0;let s=a.ascended?300:0;for(let k=6;k<t;k++)s+=10*k;return s+a.level}
function __docPts(a){return Math.max(0,Math.floor(__absLv(a)/DOC_STEP))}
/* Loyalty Points details in the Doctrine window. */
function __ascInfo(a,pts){if(pts==null||a.doctrine.cls==="EmptyDoctrine")return"";let g=ctx.game,lv=__docPts(a),q=g.heroLP(a),sp=lv+q-pts;return`<div class="ascinfo"><div class="dim">Doctrine points: ${pts} left, ${sp} spent | Levels ${lv} (1 per ${DOC_STEP} levels above ${DOC_FIRST}) + College ${q}/${MAX_LP}</div></div>`}
/* The Tower Vaults opens when The Deep Core (The Dire Descent) is cleared. */
function __towerOpen(g){let A=g.areas,DD=A.TheDireDescent,T=A.TheTower;T&&!T.unlocked&&DD&&(g.raidCompleted("TheDireDescent")||DD.epicCleared)&&g.world().unlockArea("TheTower")}

/* One-off fix: restart the progress of The Gilded Capital (D4) once per browser, on the first load after this version. */
function __resetD4(g){try{if(localStorage.getItem("igm_fix_d4_v1"))return;let a=g.areas.TheGoldenCity;if(a){a.progress=0;a.maxProgress=0}localStorage.setItem("igm_fix_d4_v1","1")}catch(e){}}
