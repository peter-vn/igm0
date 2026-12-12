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

/* ---- expansion: tinted art for new areas and monsters, scripts for new dungeons and raids, unlocks for old saves */
function __tf(image){let s=String(image),h=/~h(-?\d+)s(\d+)/.exec(s);if(h)return`sepia(.8) hue-rotate(${+h[1]-30}deg) saturate(${h[2]/100})`;let r=/~r(-?\d+)s(\d+)b(\d+)/.exec(s);return r?`hue-rotate(${r[1]}deg) saturate(${r[2]}%) brightness(${r[3]}%)`:""}
function __uimg(image){let src=IMGS()[String(image).split("~")[0]];if(!src)return"";let f=__tf(image);return`<img src="${src}"${f?` style="filter:${f}"`:""} alt="">`}
function __art(id,pre){let x=D.rw?.art?.[id],k=x?x.img:snake2(id),src=IMGS()[pre+k]??(pre==="summary_"?IMGS()["area_"+k]:void 0);return src?{src,f:x?.f}:null}
function __abg(id){let x=__art(id,"area_");return x?x.f?`--tbg:url(${x.src});--tf:${x.f};`:`--bg:url(${x.src});`:""}
function __abn(id){let x=__art(id,"summary_");return x?x.f?`--tbn:url(${x.src});--tf:${x.f};`:`--bn:url(${x.src})`:""}
function __atn(id){return D.rw?.art?.[id]?" tnt":""}
function __installExt(){let R=D.rw;if(!R?.ext)return;for(let z of R.ext){let id=z.id;if(z.kind==="dungeon")ENCOUNTER_SCALE[id]=z.enc,EXP_K[id]=z.expk,C2_DUN[id]=1,C2_EVT[id]=1,SCRIPTS[id]=plain();else{let r=R.raids2?.[id];r&&(SCRIPTS[id]=raid({last:r.last,completeAt:r.completeAt,sigLast:r.sigLast,roll:r.roll,enc:r.enc,darkness:r.dark?()=>r.dark:void 0,trigger(a,k){k==="kill_"+r.boss&&r.ach&&a.ach(r.ach)}}))}}if(R.raidOrder)RAID_ORDER.length=0,RAID_ORDER.push(...R.raidOrder),RAID_ORDER2.length=0,RAID_ORDER2.push(...R.raidOrder)}
function __unlockSweep(g){for(let a of Object.values(g.areas))if(a.unlocked)for(let u of a.def.unlocks??[]){let t=g.areas[u.area];t&&!t.unlocked&&a.maxProgress>=u.progress&&(t.unlocked=!0,t.tries=!0)}}
function __rp(u,t){return u.traitRare===t&&!!u.traitRarePlus}
function __raceOf(a){let t=String(a.traitCommon??"").replace("_PLUS",""),w=a.def?.weaponType,i=a.id>0?a.id:0;if(t==="BRUTE"||t==="ENT")return"DWARF";if(t==="FERAL")return"ELF";if(t==="BOOKWORM")return"HUMAN";return w==="type_bow"?"ELF":w==="type_dagger"?"ELF":w==="type_staff"?(i%2?"HUMAN":"ELF"):(i%2?"HUMAN":"DWARF")}
function __raceMigrate(g){for(let a of[...g.advs,...(g.tavern?.guests??[])])if(!RACES.includes(a.traitCommon)){a.traitCommon=__raceOf(a);a.traitRare&&RACE_PASS[a.traitCommon].includes(a.traitRare)&&(a.traitRare=null,a.traitRarePlus=!1)}}

var RACE_BASE={COMMON:{},HUMAN:{},ELF:{},DWARF:{}},RACE_GAIN={COMMON:{},HUMAN:{},ELF:{},DWARF:{}},RACE_AFF={COMMON:{},HUMAN:{type_sword:1.15,type_dagger:1.15,type_bow:1.15,type_staff:1.15},ELF:{type_dagger:1.3,type_bow:1.3,type_staff:1.3,type_sword:.85},DWARF:{type_sword:1.3,type_bow:1.3,type_staff:.85}};
function __rb(u,s){return u.kind==="adv"?RACE_BASE[u.traitCommon]?.[s]??0:0}
/* Race aptitude: extra (or fewer) attribute points per level = (multiplier - 1) x the class growth weight of that attribute, summed over every level gained. */
function __rg(u,s){return u.kind==="adv"?((RACE_AFF[u.traitCommon]?.[u.def.weaponType]??1)-1)*__gw(u,s):0}
var HP_PER_STR=2,REGEN_PER_STR=.04,ARMOR_PER_AGI=.05;
function extraAttack(u){return u.kind==="adv"&&!u.isMinion?Math.min(.4,stat(u,"dex")*.0025):0}

/* Items and areas of the dropped expansion: clear them from old saves (storage, equipment, recipes seen). */
function __purgeGone(g){try{for(let k of Object.keys(g.items??{}))D.items[k]||delete g.items[k];for(let a of g.advs??[])for(let s of["weapon","armor","accessory"])a[s]&&!D.items[a[s].id??a[s]]&&(a[s]=null);for(let k of Object.keys(g.seen??{}))typeof g.seen[k]==="object"&&g.seen[k]&&!Array.isArray(g.seen[k])&&Object.keys(g.seen[k]).forEach(x=>{})}catch(e){}}

/* Test squad (codes "squad" = mid-game gear, "squadmax" = best gear): 8 heroes, one per race / class line, level 90%, ready to send. */
function __testSquad(g,q){try{g.levels.quarters=Math.max(g.levels.quarters??0,20);g.levels.storage=Math.max(g.levels.storage??0,400);g.tutorial=Math.max(g.tutorial??0,99);
let LINE=(q>=1?[["DWARF","DwarfKingUnderMountain"],["HUMAN","GondorHighKing"],["ELF","CelestialRain"],["ELF","NightLament"],["ELF","StormSovereign"],["HUMAN","Archangel"],["HUMAN","BlackIdol"],["HUMAN","AngelOfWar"]]:[["DWARF","DwarfThunderer"],["HUMAN","GondorWardenWhiteCity"],["ELF","Hailstorm"],["ELF","NightSpecter"],["ELF","ElementalMagus"],["HUMAN","WhiteElder"],["HUMAN","Lich"],["HUMAN","Templar"]]),
TR=["TROLL_BLOOD","RUTHLESS","FOCUSED","NIMBLE","GIFTED","EMPATHETIC","CURSED","REACTIVE"],made=[];
for(let i=0;i<LINE.length;i++){let[race,cls]=LINE[i];if(!D.advs[cls])continue;g.addGuest(cls,race,TR[i]);let r=g.hire(0);if(r&&r.ok===!1)break;let a=g.advs[g.advs.length-1];a.level=Math.max(1,Math.round(D.advs[cls].maxLevel*.9));
 let mk=a.def.weaponType==="type_sword"?"constitution":a.def.weaponType==="type_staff"?"intelligence":"dexterity";
 for(let slot of["weapon","armor","accessory"]){let c=Object.values(D.items).filter(it=>it.type===slot&&it.stats&&!it.notSellable&&g.canEquip(a,it,slot)).map(it=>[(it.stats[mk]||0)*3+(it.stats.maxHp||0)*.12+(it.stats.defense||0)+(it.stats.magicDefense||0),it]).sort((x,y)=>x[0]-y[0]);
  if(c.length){let it=c[Math.min(c.length-1,Math.floor(c.length*q-(q>=1?1:0)))>=0?Math.min(c.length-1,Math.max(0,Math.floor(c.length*q)-(q>=1?1:0))):0][1];g.addItem(it.id,1);g.equip(a.id,slot,it.id)}}
 a.hp=maxHp(a);made.push(nameOf(a)+" ("+D.advs[cls].name+")")}
return"Test squad ready: "+made.join(", ")}catch(e){return"Test squad failed: "+e.message}}

/* ---- Warcraft III passives: Bash (basic attacks stun) and the party auras (Devotion = Defense, Trueshot = Dexterity, Brilliance = mana gain). */
var AURA_V={DEVOTION:[3,5,8,12],TRUESHOT:[6,10,16,26],BRILLIANCE:[2,4,6,8]},BASH_V=[.10,.15,.20,.25];
function __pl(u,fam){let k=u.def?.passive;if(!k||k.indexOf("PASSIVE_"+fam+"_")!==0)return-1;return["I","II","III","IV"].indexOf(k.slice(fam.length+9))}
function __auraBest(u,fam){if(u.kind!=="adv"||!QA||!QA.party||!QA.party.includes(u))return-1;let b=-1;for(let m of QA.party){if(m.hp<=0)continue;let l=__pl(m,fam);l>b&&(b=l)}return b}
function __aura(u,s){let fam=s==="def"?"DEVOTION":s==="dex"?"TRUESHOT":null;if(!fam)return 0;let b=__auraBest(u,fam);return b<0?0:AURA_V[fam][b]}
function __brill(u){let b=__auraBest(u,"BRILLIANCE");return b<0?0:AURA_V.BRILLIANCE[b]}
function __bash(g,a,t){if(a.kind!=="adv"||!t||t.hp<=0)return;let l=__pl(a,"BASH");l>=0&&rnd4()<BASH_V[l]&&g.applyStatus(t,newFx("STUN",a,1,1),0)}

// Hero lines moved to monsters in Rework 0.8: old saves map them to the closest surviving class.
var __CLS_FIX={DarkKnight:"Knight",DeathKnight:"Knight",Scourge:"Knight",Tyrant:"Knight",Overlord:"Knight",BlackRegent:"Knight",Unchained:"Necromancer",Demon:"Necromancer",InfernalLord:"Necromancer",InfernalPrince:"Necromancer",Balrog:"Necromancer"};
function __clsFix(c){return D.advs[c]?c:(__CLS_FIX[c]&&D.advs[__CLS_FIX[c]]?__CLS_FIX[c]:c)}

// Rework 0.8d: Intercession gives +20% to the hero's own HP/Con/Dex/Int (not gear/doctrine) once per hero (a.ascended = gold border). Paragon is gone.
function __ic(u,s,v){return u.ascended&&(s==="con"||s==="dex"||s==="int"||s==="hp")?v*1.2:v}
function __dropInter(g){for(let a of g.advs)a.paragon=0}

// Rework 0.8i: Warcraft III style growth: every attribute grows each level. Warrior/Mystic gains come from WC3 ratios (Mountain King 3:1.5:1.5, Paladin and Death Knight 2.7:1.5:1.8, Blood Mage 3:2:1, Lich 3.4:2:1), scaled so the main stat stays +1 per level.
function __gw(u,s){let w=u.def.weaponType;return(w==="type_sword"?{con:1,dex:.55,int:.6}:w==="type_staff"?{int:1,con:.6,dex:.3}:w==="type_bow"?{dex:1,con:.6,int:.6}:{dex:.6,con:.4,int:.5})[s]??0}
