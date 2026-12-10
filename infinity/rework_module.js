/* ===== IGM Rework module: per-dungeon difficulty scaling and small helpers ===== */
var __MF=1,__DF=1,__EF=1;
function __main(u){let w=u.def.weaponType;return w==="type_sword"?"con":w==="type_staff"?"int":"dex"}
/* The data file carries D.rw = {mf:{areaId:x}, ef:{areaId:x}}: monster HP/damage factor and experience factor of each area at its place in the new order. */
function __setScale(a){let r=D.rw??{};__MF=r.mf?.[a.id]??1,__DF=r.df?.[a.id]??__MF,__EF=r.ef?.[a.id]??1}
function __scaleDef(def){return __MF===1&&__DF===1&&__EF===1?def:{...def,hp:Math.max(1,Math.round(def.hp*__MF)),minDamage:Math.round((def.minDamage??0)*__DF),maxDamage:Math.round((def.maxDamage??0)*__DF),exp:Math.round((def.exp??0)*__EF)}}
var itemTypeLabel=it=>{let k=it.type==="weapon"?it.weaponKind&&"type_"+it.weaponKind:it.type==="armor"?it.armorKind&&"type_armor_"+it.armorKind:"";return k&&D.strings[k]||String(it.type).toUpperCase()};
/* Loyalty Points are per hero again: on the first load, every hero with a doctrine keeps the College level it had as its own LP. */
function __lpMigrate(g){try{if(localStorage.getItem("igm_lp_perhero_v1"))return;let Q=g.quests;for(let a of g.advs){let d=(a.doctrine?.cls||"").replace("DoctrineOf",""),h=Q.hero[a.id],l=Q.lp[d];h&&l&&l.level>h.level&&(h.level=Math.min(MAX_LP,l.level),h.progress=0)}for(let d of DOCTRINES)Q.lp[d]={level:0,progress:0};localStorage.setItem("igm_lp_perhero_v1","1")}catch(e){}}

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

/* ---- expansion: tinted art for new areas and monsters, scripts for new dungeons and raids, unlocks for old saves */
function __tf(image){let s=String(image),h=/~h(-?\d+)s(\d+)/.exec(s);if(h)return`sepia(.8) hue-rotate(${+h[1]-30}deg) saturate(${h[2]/100})`;let r=/~r(-?\d+)s(\d+)b(\d+)/.exec(s);return r?`hue-rotate(${r[1]}deg) saturate(${r[2]}%) brightness(${r[3]}%)`:""}
function __uimg(image){let src=IMGS()[String(image).split("~")[0]];if(!src)return"";let f=__tf(image);return`<img src="${src}"${f?` style="filter:${f}"`:""} alt="">`}
function __art(id,pre){let x=D.rw?.art?.[id],k=x?x.img:snake2(id),src=IMGS()[pre+k]??(pre==="summary_"?IMGS()["area_"+k]:void 0);return src?{src,f:x?.f}:null}
function __abg(id){let x=__art(id,"area_");return x?x.f?`--tbg:url(${x.src});--tf:${x.f};`:`--bg:url(${x.src});`:""}
function __abn(id){let x=__art(id,"summary_");return x?x.f?`--tbn:url(${x.src});--tf:${x.f};`:`--bn:url(${x.src})`:""}
function __atn(id){return D.rw?.art?.[id]?" tnt":""}
function __installExt(){let R=D.rw;if(!R?.ext)return;for(let z of R.ext){let id=z.id;if(z.kind==="dungeon")ENCOUNTER_SCALE[id]=z.enc,EXP_K[id]=z.expk,C2_DUN[id]=1,C2_EVT[id]=1,SCRIPTS[id]=plain();else{let r=R.raids2?.[id];r&&(SCRIPTS[id]=raid({last:r.last,completeAt:r.completeAt,sigLast:r.sigLast,roll:r.roll,enc:r.enc,darkness:r.dark?()=>r.dark:void 0,trigger(a,k){k==="kill_"+r.boss&&r.ach&&a.ach(r.ach)}}))}}if(R.raidOrder)RAID_ORDER.length=0,RAID_ORDER.push(...R.raidOrder),RAID_ORDER2.length=0,RAID_ORDER2.push(...R.raidOrder)}
function __unlockSweep(g){for(let a of Object.values(g.areas))if(a.unlocked)for(let u of a.def.unlocks??[]){let t=g.areas[u.area];t&&!t.unlocked&&a.maxProgress>=u.progress&&(t.unlocked=!0,t.tries=!0)}}
