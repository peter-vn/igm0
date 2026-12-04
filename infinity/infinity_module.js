/* ===== IGM Infinity module: endless dungeon depth, Infinity Tower, Abyss Stones, Abyss points, endless Ascension ===== */
var INF={rooms:25,slope:.15,ck:5,minCleared:3,stoneP:.001,stoneMax:.025,stoneK:.1,rP:5e-4,rFrom:10,towerR:.2,gems10:50,upgPct:.05,upgCost:10},UPG={},__MF=1,__EF=1,__PM=null;
function __infData(D){
 D.items.AbyssStone||(D.items.AbyssStone={id:"AbyssStone",name:"Abyss Stone",type:"material",image:"abyssal_ingot",price:0,notSellable:!0,desc:"A shard of the endless deep. Spend stones in the adventurer window to add permanent points to the main stat.",sources:[]});
 let LL=D.areas.LostLands;LL&&!D.areas.InfinityTower&&(D.areas.InfinityTower={...LL,id:"InfinityTower",name:"Infinity Tower",nameKey:"",unlocks:[],merchantRegular:[],merchantSpecial:[]});
 let pw={};for(let id of DUNGEON_ORDER){let a=D.areas[id],es=(a?.enemyPool??[]).map(e=>D.enemies[e]).filter(Boolean);if(!es.length)continue;let m=f=>es.reduce((s,e)=>s+f(e),0)/es.length;pw[id]={hp:m(e=>+e.hp||0),dmg:m(e=>((+e.minDamage||0)+(+e.maxDamage||0))/2),exp:m(e=>+e.exp||0)}}D.infPow=pw;
 let rk={};for(let a of Object.values(D.areas))+a.areaType!==0&&a.nameKey&&(rk[a.nameKey]=a.id);
 let byRaid={};for(let it of Object.values(D.items))for(let s of it.sources??[])rk[s]&&["weapon","armor","accessory","material"].includes(it.type)&&(byRaid[rk[s]]??(byRaid[rk[s]]=[])).push(it.id);
 D.infUpg=new Set(Object.values(byRaid).flat().filter(id=>["weapon","armor","accessory"].includes(D.items[id].type)));
 let rp={};for(let id of DUNGEON_ORDER)rp[id]=[...new Set((D.areas[id]?.unlocks??[]).flatMap(u=>byRaid[u.area]??[]))];D.infRPool=rp;
 D.infRaidTo={};for(let id of DUNGEON_ORDER)for(let u of D.areas[id]?.unlocks??[])D.infRaidTo[u.area]=id;
}
function __pmax(c){if(!__PM){__PM={};for(let a of Object.values(D.advs))for(let n of a.nextClasses??[])__PM[n]=Math.max(__PM[n]??0,a.maxLevel)}return __PM[c]??0}
function __main(u){let w=u.def.weaponType;return w==="type_sword"?"con":w==="type_staff"?"int":"dex"}
var __rr=x=>Math.floor(x)+(rnd3()<x%1?1:0),__ck=d=>d<INF.ck?1:Math.floor(d/INF.ck)*INF.ck;
function __cleared(G){return G?DUNGEON_ORDER.filter(id=>(G.areas[id]?.maxProgress??0)>=MAX_PROGRESS):[]}
function __towerBase(G){let c=__cleared(G);return c[c.length-1]??"EnchantedForest"}
function __towerRPool(G){return[...new Set(__cleared(G).flatMap(id=>D.infRPool?.[id]??[]))]}
function __pickSrc(a){let c=__cleared(a.G);a.srcId=c.length?c[Math.floor(rnd3()*c.length)]:"EnchantedForest"}
function __setScale(a){let mf=1,ef=1,d=a.depth||1;
 if(a.id==="InfinityTower"){a.srcId||__pickSrc(a);let P=D.infPow??{},b=P[__towerBase(a.G)],s=P[a.srcId];b&&s&&(mf=Math.max(1,Math.sqrt(b.hp/Math.max(1,s.hp)*(b.dmg/Math.max(1,s.dmg)))),ef=Math.max(1,b.exp/Math.max(1,s.exp)));mf*=(1+INF.slope*(d-1))*(d%10===0?1.5:1),ef*=2-Math.pow(.9,d-1)}
 else a.isDungeon&&d>1&&(mf=1+INF.slope*(d-1),ef=2-Math.pow(.9,d-1));
 __MF=mf,__EF=ef}
function __scaleDef(def){return __MF===1&&__EF===1?def:{...def,hp:Math.max(1,Math.round(def.hp*__MF)),minDamage:Math.round((def.minDamage??0)*__MF),maxDamage:Math.round((def.maxDamage??0)*__MF),exp:Math.round((def.exp??0)*__EF)}}
function __towerRoll(a){let src=a.G?.areas[a.srcId];if(!src)return[];let lg=src.logging;src.logging=!1;try{return src.rollEnemies()}finally{src.logging=lg}}
function __towerUnlock(a){let G=a.G;if(!G||G.areas.InfinityTower?.unlocked||__cleared(G).length<INF.minCleared)return;a.world.unlockArea("InfinityTower"),a.log("The Infinity Tower has appeared! (Dungeons tab)","y")}
function __towerStep(a){a.quest("longMarch",1),a.recap.rooms++,a.progress++,a.maxProgress<a.progress&&(a.maxProgress=a.progress);if(a.progress<INF.rooms)return;
 let f=a.depth||1,st=__rr((1+Math.floor(f/5))*INF.stoneK);st>0&&a.addDrop("AbyssStone",st),a.log(`Floor ${f} cleared!${st>0?` Found ${st} Abyss Stone${st>1?"s":""}.`:""}`,"y");
 if(f>=INF.rFrom){let pool=__towerRPool(a.G);if(pool.length&&rnd3()<INF.towerR){let id=pool[Math.floor(rnd3()*pool.length)];a.addDrop(id,1),a.log(`The tower yields ${D.items[id]?.name??id}!`,"y")}}
 f%10===0&&f>(a.gemFloor||0)&&(a.gemFloor=f,a.G&&(a.G.gems+=INF.gems10),a.log(`First clear of floor ${f}: +${INF.gems10} gems.`,"y"));
 a.depth=f+1,a.maxDepth=Math.max(a.maxDepth||1,a.depth),a.progress=0,__pickSrc(a),a.log(`Floor ${a.depth}: rooms drawn from ${D.areas[a.srcId]?.name??a.srcId}.`,"y")}
function __deepStep(a){a.lap=(a.lap||0)+1;if(a.lap<MAX_PROGRESS)return;a.lap=0;let d=a.depth||1;
 let st=d>=2?__rr(d*INF.stoneK):0;st>0&&(a.addDrop("AbyssStone",st),a.log(`Depth ${d} completed: found ${st} Abyss Stone${st>1?"s":""}.`,"y"));
 a.maxDepth=Math.max(a.maxDepth||1,d+1);
 a.deep!==!1?(a.depth=d+1,a.log(`Going deeper: depth ${d+1} (monsters x${(1+INF.slope*d).toFixed(2)}).`,"y")):a.log(`Depth ${d+1} unlocked.`,"y")}
function __onWipe(a){let d=a.depth||1;if(a.id==="InfinityTower"){let c=__ck(d);c!==d&&a.log(`Back to floor ${c}.`,"r"),a.depth=c,a.progress=0,__pickSrc(a)}else if(a.isDungeon){if(d>1&&a.deep!==!1){let c=__ck(d);c!==d&&a.log(`Back to depth ${c}.`,"r"),a.depth=c}a.lap=0}}
function __infLoot(a,logDrop){let d=a.depth||1,tw=a.id==="InfinityTower";if(!tw&&!(a.isDungeon&&d>1))return!1;
 let any=!1,ps=Math.min(INF.stoneMax,INF.stoneP*(tw?2*d:d-1)),pool=tw?__towerRPool(a.G):D.infRPool?.[a.id]??[],rOk=d>=INF.rFrom&&pool.length>0;
 for(let c of a.corpses){rnd3()<ps&&(a.addDrop("AbyssStone",1),logDrop(c,"AbyssStone",1),any=!0);if(rOk&&rnd3()<INF.rP){let id=pool[Math.floor(rnd3()*pool.length)];a.addDrop(id,1),logDrop(c,id,1),any=!0}}return any}
function __depthSteps(a){let m=a.maxDepth||1,st=[1];for(let k=INF.ck;k<=m;k+=INF.ck)st.push(k);let d=a.depth||1;st.includes(d)||st.push(d);return st.sort((x,y)=>x-y)}
function __depthLine(a){let tw=a.id==="InfinityTower",d=a.depth||1;if(!tw&&!(a.isDungeon&&((a.maxDepth||1)>1||a.progress>=MAX_PROGRESS)))return"";
 let mf=(1+INF.slope*(d-1)).toFixed(2);return`<p class="dim" style="margin:4px 0;text-align:center">${tw?`Floor ${d} (best ${a.maxDepth||1}) · room ${a.progress}/${INF.rooms} · ${esc(D.areas[a.srcId]?.name??"")}`:`Depth ${d} (best ${a.maxDepth||1}) · ${a.lap||0}/${MAX_PROGRESS} rooms · monsters x${mf}`}</p>`}
function __depthPick(a){let tw=a.id==="InfinityTower";if(!tw&&!(a.isDungeon&&(a.maxDepth||1)>1))return"";let d=a.depth||1;
 let fx='style="flex:1;min-width:0"',rw='style="display:flex;gap:8px;margin:8px 0"';return`<div ${rw}><button class="wide" ${fx} data-act="infDepth" data-id="${a.id}" data-d="-1">&minus;</button><button class="wide" ${fx} disabled>${tw?"Floor":"Depth"} ${d}</button><button class="wide" ${fx} data-act="infDepth" data-id="${a.id}" data-d="1">+</button></div>${tw?"":`<div ${rw}><button class="wide" ${fx} data-act="infDeep" data-id="${a.id}">Go deeper: ${a.deep===!1?"OFF":"ON"}</button></div>`}<p class="dim rnote">${tw?`${INF.rooms} rooms per floor, checkpoint every ${INF.ck} floors. Rooms come from a random cleared dungeon, scaled to your hardest cleared dungeon.`:`Each ${MAX_PROGRESS} rooms opens the next depth (+${INF.slope*100}% monster HP and damage per depth). A wipe returns to the last checkpoint (every ${INF.ck}).`}</p>`}
var __spCost=p=>10*(1+Math.floor(p/10));
function __spHtml(a,isG){if(isG)return"";let g=ctx.game,sp=a.sp||0,c=__spCost(sp),st=g.items.AbyssStone??0,m=__main(a).toUpperCase(),n10=0,left=st,p=sp;for(let i=0;i<10;i++){let k=__spCost(p);if(left<k)break;left-=k,p++,n10++}
 return`<div style="display:flex;gap:6px;align-items:center;margin:6px 0"><span class="orange" style="flex:1;min-width:0;line-height:1.25">Abyss +${sp} ${m}<br><small class="dim">${st} stones</small></span><button class="mini" data-act="spAdd" data-id="${a.id}" data-n="1" ${st>=c?"":"disabled"}>+1 (${c})</button><button class="mini" data-act="spAdd" data-id="${a.id}" data-n="10" ${n10>1?"":"disabled"}>+${Math.max(n10,10)}</button></div>`}
var itemTypeLabel=it=>{let k=it.type==="weapon"?it.weaponKind&&"type_"+it.weaponKind:it.type==="armor"?it.armorKind&&"type_armor_"+it.armorKind:"";return k&&D.strings[k]||String(it.type).toUpperCase()};
function __collegeMigrate(g,sq){let Q=g.quests,H=sq?.hero;if(!H||!Object.keys(H).length)return;for(let h of Object.values(H)){let l=Q.lp[h.doc];l&&(h.level>l.level||h.level===l.level&&h.progress>l.progress)&&(l.level=Math.min(MAX_LP,h.level),l.progress=h.level>=MAX_LP?0:h.progress)}Q.hero={};if(DOCTRINES.every(d=>!(Q.lists[d]??[]).length)){let k=Q.kings;Q.extract(g.advs,g.difficulty()),Q.kings=k}}

function __lootRec(id){let g=ctx.game,it=D.items[id];if(!it||!known(id))return"";let sp=x=>`<span class="itile sm">${sprite(D.items[x.item]?.image,D.items[x.item]?.name)}<i>${x.n}</i></span>`,row=(ings,plus)=>ings.map(sp).join(plus?'<span class="pl">+</span>':""),all=Object.values(D.recipes).filter(r=>g.recipeKnown(r)),from=all.filter(r=>r.result===id),into=all.filter(r=>r.ingredients.some(x=>x.item===id)),blk=(t,rs)=>rs.length?`<h4>${esc(t)}</h4>`+rs.map(r=>`<div class="rrow">${row(r.ingredients,!0)}<span class="ar"></span>${row([{item:r.result,n:1}])}</div>`).join(""):"";return blk(S2("builds_from"),from)+blk(S2("builds_into"),into)}

function __ascInfo(a,pts){let g=ctx.game,cyc=a.cyc||1,head=`<p class="orange">Ascension ${cyc}: +${Math.floor(a.flat||0)} ${__main(a).toUpperCase()} kept, next levels +${1+.5*cyc} ${__main(a).toUpperCase()} each</p>`;if(pts==null||a.doctrine.cls==="EmptyDoctrine")return head;let ml=a.def.maxLevel,lv=Math.trunc((Math.trunc((ml-5)*.5*Math.trunc(ml/5))+a.level)/15)+3,q=g.heroLP(a),sp=lv+q-pts;return head+`<p class="dim">${pts} Loyalty Points available (${sp} spent)<br>From level: ${lv} &nbsp;|&nbsp; From College quests: ${q}/${MAX_LP}</p>`}
