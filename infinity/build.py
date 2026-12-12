#!/usr/bin/env python3
"""Build IGM Rework index.html (Infinity base) from the Circle 2 port by exact, asserted replacements.
Run order: merge_data.py -> rework_data.py -> build.py"""
import re, sys, os, glob, hashlib
D = os.path.dirname(os.path.abspath(__file__))
s = open(os.path.join(D,'base-circle2-c2-0.29.html'), encoding='utf-8').read()
mod = open(os.path.join(D,'rework_module.js'), encoding='utf-8').read()

def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count:
        sys.exit(f'pattern count {n} != {count}: {old[:90]!r}')
    s = s.replace(old, new)

rep('<title>Idle Guild Master: Circle 2', '<title>IGM Rework')
# storage empty text: let it span the whole grid row instead of one 68px cell
rep('.dim { color: var(--dim); }', '.dim { color: var(--dim); }\n.igrid > .dim { grid-column: 1 / -1; }')
# reforged items: image key "<sprite>~h<hue>s<sat>" = the same sprite with a CSS tint
rep('src=IMGS()[image];return src?`<span class="sp-img"><img src="${src}" alt=""></span>`',
    'src=IMGS()[String(image).split("~")[0]],tf=__tf(image);return src?`<span class="sp-img"><img src="${src}"${tf?` style="filter:${tf}"`:""} alt=""></span>`')
# Evo34 Vial removed
rep('Evo34Vial:2500,', '')
rep('"Evo23Vial","Evo34Vial","Intercession"]', '"Evo23Vial","Intercession"]')
rep('"Evo23Vial","Evo23Vial2","Evo34Vial"].includes(id)', '"Evo23Vial","Evo23Vial2"].includes(id)')
rep('Evo12 and Evo34 Vials and Intercession 2,500', 'Evo12 Vial and Intercession 2,500')

rep('content="Guild Master">', 'content="IGM Rework">')
rep('g.storage.removeItem("igm_web_save_v1")', 'g.storage.removeItem(SAVE_KEY)')
rep('esum=(u,k)=>equip(u).reduce((s,e)=>s+(typeof e.stats?.[k]=="number"?e.stats[k]:0),0)',
    '__es1=(e,k)=>{if(!e)return 0;let v=e.stats?.[k];return typeof v=="number"?v:0},esum=(u,k)=>u.kind==="adv"?__es1(u.weapon,k)+__es1(u.armor,k)+__es1(u.accessory,k):0')
rep('tick(){if(this.exploringIds.length){', 'tick(){__setScale(this);try{return this.__tick()}finally{__MF=1,__DF=1,__EF=1}}__tick(){if(this.exploringIds.length){')
rep('function makeEnemy(cls){let def=D.enemies[cls];if(!def)throw new Error("No enemies "+cls);', 'function makeEnemy(cls){let def=D.enemies[cls];if(!def)throw new Error("No enemies "+cls);def=__scaleDef(def);')
rep('function c2xAutoMW(g){let A=g.c2x?.auto;return!!A&&(A.sell>0||A.craft)}', 'function c2xAutoMW(g){return!1}')
rep('(c2xTwS(g),c2xAuto(g))', '(c2xTwS(g),__towerOpen(g))')
rep('let N=x.auto.retreat;N>0&&a.isDungeon&&s.wsk>=N&&!a.terminationRequested&&(a.terminationRequested=!0,s.wsk=0,s.wm=a.maxProgress,c2xJ(g,"retreat",`Team recalled from ${c2xNm(a.id)} after ${N} wipes in a row.`))}', '}')
rep("""${it("⚙️","Automation",'data-open="c2auto"')}""", '')
rep('; automation (Menu → Automation) keeps running while you are away.', '.')
rep('${x.auto.collect?" (auto-collect is on)":""}', '')
rep('stuck teams, auto-recalls, rewards', 'stuck teams, rewards')
rep('auto:{collect:!0,sell:0,craft:!1,equip:!1,drink:!1,retreat:5}', 'auto:{collect:!1,sell:0,craft:!1,equip:!1,drink:!1,retreat:0}')
rep('x.auto={...d.auto,...x.auto},', 'x.auto={...d.auto},')
rep('<div class="itype">${esc(String(it.type).toUpperCase())}</div>', '<div class="itype">${esc(itemTypeLabel(it))}</div>')
rep('for(let u of missingUniques(g))special.push(offer(u,1,1,!0));', '')
rep('this.merchant=s.merchant??this.merchant,', 'this.merchant=s.merchant??this.merchant,this.merchant.special=(this.merchant.special??[]).filter(o=>!(UNIQUES.includes(o.item)&&o.price<=1)),')
rep('km.hidden=!ctx.game.msgs.toShow.length),renderModal(),', 'km.hidden=!ctx.game.msgs.toShow.length),renderModal(),ui.dlg&&ui.stack?.length){let plain2=["storage","merchant","workshop","market","tavern","shelter","bestiary","quarters","quests","achievements","settings","help","recall","drawer"],k=ui.stack.map(x=>x.dlg===ui.dlg&&(plain2.includes(x.dlg)||String(x.oid??"")===String(ui.oid??""))).lastIndexOf(!0);k>=0&&(ui.stack.length=k)}if(')
rep('foot:`${btn("reportNew",null,"Since then")}<button class="tx lft" data-open="c2journal">JOURNAL</button>`', 'foot:`<button class="tx lft" data-c2x="reportNew">REFRESH</button><button class="tx lft" data-open="c2journal">JOURNAL</button>`')
rep('function closeDlg(){', 'function petGone(){let top=ui.stack?.[ui.stack.length-1];top?.dlg==="item"&&ui.keepItem===top.oid?(ui.stack.pop(),ui.dlg="item",ui.oid=top.oid,ui.okind=top.okind):(ui.dlg="shelter",ui.stack=[]),ui.back=null}function closeDlg(){')
rep('res(g.mergePet(src.id,dst.id))&&(ui.dlg="shelter",ui.stack=[]),render()', 'res(g.mergePet(src.id,dst.id))&&petGone(),render()')
rep('res(g.mergePet(advId,tgt)),ui.dlg="shelter",render()', 'res(g.mergePet(advId,tgt))&&petGone(),render()')
rep('res(g.freePet(advId)),ui.dlg="shelter",render()', 'res(g.freePet(advId)),petGone(),render()')
rep('ui.pressing=!0;', 'ui.swallow=!1,ui.pressing=!0;')
rep('(ui.tapAt=performance.now(),', '(ui.swallow=!0,')
rep('if(ui.tapAt&&performance.now()-ui.tapAt<350){ui.tapAt=0;return}', 'if(ui.swallow){ui.swallow=!1;return}')
rep('PER_HERO=!0', 'PER_HERO=!1')
rep('heroLP(a){return this.quests.hero[a.id]?.level??0}', 'heroLP(a){return __docOK(a)&&a.doctrine?Math.min(MAX_LP,this.doctrineLP(a.doctrine.cls)):0}')
rep('syncQuests(){this.quests.syncHeroes(this.advs,this.difficulty())}', 'syncQuests(){this.quests.hero={}}')
rep('return docs.some(a=>this.heroLP(a)<10)||new Set(docs.map(a=>D.doc.doctrines[a.doctrine.cls]?.lp).filter(Boolean)).size<8?Math.min(250,docs.length*10+100):100}', 'return Math.min(250,docs.length*10+100)}')
rep('for(let h of Object.values(g.quests.hero))h.level=10,h.progress=0,n++;return`${n} adventurers set to 10 LP.`', 'for(let d of DOCTRINES)g.quests.lp[d].level=10,g.quests.lp[d].progress=0,n++;return`${n} colleges set to 10 LP.`')
_a = 'colleges=DOCTRINES.map(d=>{let heroes=g.advs.filter(a=>Q2.hero[a.id]&&Q2.hero[a.id].doc===d);'
_b = '}).join("");return{title:S2("dialog_quests_title"),foot,body:'
assert s.count(_a) == 1, 'colleges start'
_i = s.find(_a); _j = s.find(_b, _i); assert _j > _i, 'colleges end'
s = s[:_i] + 'colleges=DOCTRINES.map(d=>{let l=Q2.lp[d],qs=Q2.lists[d]??[],hs=g.advs.filter(a=>__docOK(a)&&D.doc.doctrines[a.doctrine?.cls]?.lp===d);if(!qs.length&&!hs.length&&!l.level)return"";let max=l.level>=MAX_LP;return`<div class="o-qgrp"><div class="o-qhead"><b>${esc(S2("quest_group_name_college_of_"+d.toLowerCase()))}</b> <b class="o-qlp ${max?"o-ascn":"brass"}">${esc(S2("dialog_quests_lp_formatted",l.level))}</b></div><div class="o-qprog ${max?"o-ascn":""}">${esc(max?S2("max"):S2("dialog_quests_progress_formatted",starsToNext(l.level)-l.progress))}</div>${hs.length?`<div class="o-qhero"><span class="o-qhn"><small>${hs.map(a=>esc(a.nick)).join(", ")}</small></span></div>`:""}${qs.map(q=>questCard(q,stars(STAR_REWARD[q.rarity]),q.key,!1)).join("")}</div>`' + s[_j:]
rep('return this.syncQuests(),!0}save(){', 'return __collegeMigrate(this,s.quests),__resetD4(this),__unlockSweep(this),this.syncQuests(),!0}save(){')
rep('<style>.c2x h3{', '<style>.dlg.d-storage .glist .igrid,.dlg.d-storage .igrid,.dlg.d-merchant .glist .igrid,.dlg.d-merchant .igrid,.dlg.d-loot .itiles.loot{grid-template-columns:repeat(auto-fill,52px);gap:8px 6px;justify-content:space-between}.dlg.d-storage .igrid .itile,.dlg.d-merchant .igrid .itile,.dlg.d-loot .itiles.loot .itile{width:52px;height:52px;border-radius:10px}.dlg.d-storage .itile i,.dlg.d-merchant .itile i,.dlg.d-loot .itile i{font-size:var(--fs-xs);right:4px;bottom:1px}.dlg.d-storage .itile .star,.dlg.d-merchant .itile .star{width:12px;height:12px;top:3px;right:3px}.dlg .eqrow{min-height:84px}.dlg .eqrow .qi{width:84px}.c2x h3{')
rep('collectDrops(areaId){let a=this.areas[areaId],favs=this.pets.filter(p=>p.favourite),tg=favs.length?favs:this.pets,feedPower=0,left=[],took=[];', 'collectDrops(areaId){let a=this.areas[areaId],favs=this.pets.filter(p=>p.favourite),tg=favs,feedPower=0,left=[],took=[];')
rep('if(it?.type==="egg"){while(n>0&&this.pets.length<cap.shelter(this)){let id=this.pets.reduce((m,p)=>Math.max(m,p.id),-1)+1,pet=hatch(d.id,id);if(!pet)break;this.pets.push(pet),n--}}else if(isFood&&tg.length){', 'if(isFood&&tg.length){')
rep('{let v=u.accessory.stats?.[EQ_KEY[s]];typeof v=="number"&&(eq+=v)}', 'eq+=__es1(u.accessory,EQ_KEY[s]);')
rep('chestFull(){return this.drops.reduce((s,d)=>s+d.n,0)>=2e3}', 'chestCap(){return this.G?.redeemed?.includes("chest20k")?2e4:2e3}chestFull(){return this.drops.reduce((s,d)=>s+d.n,0)>=this.chestCap()}')
rep('GIFT_CODES={devtools(g){', 'GIFT_CODES={squad(g){return __testSquad(g,.5)},squadmax(g){return __testSquad(g,1)},chest20k(g){return"Loot chests now hold 20,000 items instead of 2,000."},devtools(g){')
rep('<button class="chest ${tot>=2e3?"full":""}"', '<button class="chest ${tot>=a.chestCap()?"full":""}"')
rep('${pic(tot>=2e3?"loot_chest_full":"loot_chest")||""}<small>${tot}/2k</s', '${pic(tot>=a.chestCap()?"loot_chest_full":"loot_chest")||""}<small>${tot}/${a.chestCap()/1e3}k</s')
rep('var growthBonus=(u,s)=>{', 'var growthBonus=(u,s)=>{let a=ascMul(u),c=u.__gb;return(!c||c.cls!==u.cls||c.lv!==u.level||c.a!==a)&&(c=u.__gb={cls:u.cls,lv:u.level,a}),c[s]??(c[s]=__gb0(u,s))},__gb0=(u,s)=>{')
rep('fl(key,args,flags=""){this.log(F(key,...args),flags)}', 'fl(key,args,flags=""){this.logging&&this.log(F(key,...args),flags)}')
rep('barLoop=t=>{if(!barsShown()){barOn=!1;return}try{liveBars()}catch{}requestAnimationFrame(barLoop)}', 'barLoop=t=>{if(!barsShown()){barOn=!1;return}if(t-lastBar>=50){lastBar=t;try{liveBars()}catch{}}requestAnimationFrame(barLoop)}')
rep('for(let[key,o]of Object.entries(C2DECO)){try{let im=await load(o.base||key);if(!im)continue;', 'await Promise.all(Object.entries(C2DECO).map(async([key,o])=>{try{let im=await load(o.base||key);if(!im)return;')
rep('if(url)globalThis.__DECO[key]=url}catch(e){}}}function fromPack(', 'if(url)globalThis.__DECO[key]=url}catch(e){}}))}function fromPack(')
rep('matching(key){return[...this.all(),...Object.values(this.hero).map(h=>h.q).filter(Boolean)].filter(q=>q.key===key)}', 'matching(key){let o=[];for(let q of this.kings)q.key===key&&o.push(q);for(let d of DOCTRINES)for(let q of this.lists[d]??[])q.key===key&&o.push(q);for(let h of Object.values(this.hero))h.q&&h.q.key===key&&o.push(h.q);return o}')
rep('function c2Affix(id){if(!C2_DUN[id])return null;let day=new Date().toDateString();', 'var __DS={t:-1,s:""};function c2Affix(id){if(!C2_DUN[id])return null;let now=Date.now();now-__DS.t>=1e3&&(__DS={t:now,s:new Date(now).toDateString()});let day=__DS.s;')
rep('tiles=ids.map(id=>{let it=D.items[id];return`<button class="itile" data-open="item" data-id="${id}">${sprite(it.image,it.name)}<i>${g.items[id]}</i></button>`}).join("");return{title:S2("headquarters_storage_name"),body:`<div class="fgrid">',
 'SELON=!!ui.stSelOn,SEL=ui.stSel??{},tiles=ids.map(id=>{let it=D.items[id];return SELON?`<button class="itile ${SEL[id]?"picked":""} ${it.notSellable?"dis":""}" data-act="stPick" data-id="${id}">${sprite(it.image,it.name)}<i>${g.items[id]}</i></button>`:`<button class="itile" data-open="item" data-id="${id}">${sprite(it.image,it.name)}<i>${g.items[id]}</i></button>`}).join(""),SC=Object.keys(SEL).filter(i=>SEL[i]&&(g.items[i]??0)>0).length;return{title:S2("headquarters_storage_name"),foot:SELON?`<button class="tx" data-act="stAll">ALL</button><button class="tx orange" data-act="stSell" ${SC?"":"disabled"}>SELL (${SC})</button>`:"",body:`<button class="mini stmode ${SELON?"on":""}" data-act="stMode">${SELON?"Cancel selection":"Select to sell"}</button><div class="fgrid">')
rep('case"stToggle":', 'case"stMode":ui.stSelOn=!ui.stSelOn,ui.stSel={},render();break;case"stPick":{ui.stSel??={};let _it=D.items[id];_it&&!_it.notSellable&&(ui.stSel[id]?delete ui.stSel[id]:ui.stSel[id]=1),render();break}case"stAll":{ui.stSel={};for(let i of Object.keys(g.items))(g.items[i]??0)>0&&D.items[i]&&!D.items[i].notSellable&&((ui.stVis??"all")==="all"||({weapons:["weapon"],armors:["armor"],accessories:["accessory"],consumables:["food","potion","consumable","egg","upgrade"],materials:["material"]})[ui.stVis].includes(D.items[i].type))&&(ui.stSel[i]=1);render();break}case"stSell":{let L=Object.keys(ui.stSel??{}).filter(i=>(g.items[i]??0)>0),free=cap.market(g)-g.market.length-g.sold.length,pick=L.slice(0,Math.max(0,free));if(!pick.length){toast("Market is full.",!0);break}let tot=pick.reduce((s,i)=>s+sellPrice(D.items[i])*g.items[i],0);ask(`Sell ${pick.length} item type(s) (all copies, about ${fmt(tot)} gold)?${L.length>pick.length?" Only "+pick.length+" fit the market queue; the rest stay selected.":""}`,()=>{let n=0;for(let i of pick)g.sell(i,Math.min(g.items[i],99999)).ok&&(n++,delete ui.stSel[i]);toast(`Listed ${n} item type(s).`),render()},"SELL");break}case"stToggle":')
rep('<style>.dlg.d-storage .glist .igrid,', '<style>.d-hero .desc{font-size:var(--fs-sm)}.ascinfo{font-size:.8rem;line-height:1.35;margin:0 0 8px}.dlg.d-storage .stmode{margin:0 0 10px}.dlg .itile.picked{outline:3px solid #f5a623;outline-offset:-3px;filter:brightness(1.25)}.dlg .itile.dis{opacity:.35}@media (min-width:1000px){.modal .dlg:not(.drawerdlg){width:min(420px,100%);max-height:min(860px,calc(100dvh - 24px))}}.dlg.d-storage .glist .igrid,')
rep('<div class="desc">${esc(String(tip)).replace(/\\n/g,"<br>")}</div>`}function gearHelp', '<div class="desc">${esc(String(tip)).replace(/\\n/g,"<br>")}</div>${ui.eh?.startsWith?.("loot:")?__lootRec(ui.eh.slice(5)):""}`}function gearHelp')
rep('<p class="dim">${pts} Loyalty Points available</p>', '${__ascInfo(a,pts)}')
rep('return{title:"Doctrine",body:`<div class="row"><select id="doc-${a.id}">', 'return{title:"Doctrine",body:`${__ascInfo(a)}<div class="row"><select id="doc-${a.id}">')

# ---- identity
rep('var SAVE_KEY="igm_web_save_v1",SAVE_VERSION=1,', mod + 'var SAVE_KEY="igm_rework_save_v1",SAVE_VERSION=1,')
rep('WEB_VERSION="C2-0.29 (base 1.2.48 (2026-11-16))"', 'WEB_VERSION="Rework 0.8 (2026-12-12): Circle 2 C2-0.29 + web 1.3.4 fixes + Middle-earth"')
NOTES = [
 "Warcraft III hero abilities (Rework 0.6): Dwarf line gets Bash (basic attacks can stun), Gondor Steward line gets Devotion Aura (+Defense to the party), Marksman line gets Trueshot Aura (+Dexterity to the party), Elementalist line gets Brilliance Aura (+mana gain). Auras need the hero alive in the fight. Attack speed from Dexterity now uses the original EXTRA_ATTACK end-of-turn action (the same one as Swift as the Mearas), at 0.25% per Dexterity. Armor from Agility is 0.05 Defense per Dexterity.",
 "Doctrines are renamed after Middle-earth peoples (Shadow, White Council, Durin, Valar, Shire, Lórien, Riders, Gondor); numbers are unchanged.",
 "Warcraft III attributes (Rework 0.4): Strength (Constitution) gives max HP and regeneration, Agility (Dexterity) gives armor and attack speed, Intelligence feeds mana regeneration, and the main attribute still sets the damage. Attack speed works as a chance for a second action in the same turn (0.25% per Dexterity, at most 40%).",
 "Middle-earth (Rework 0.3): every adventurer has a Race instead of a main trait; races never change and no class line is tied to a race (a Footman can be a Dwarf, an Elf...). A race is an aptitude: it multiplies how fast all attributes grow per level for each weapon line. Human: no bonus or penalty. High Human: x1.15 with every weapon line. Elf: x1.3 with daggers, bows and staffs, x0.85 with swords. Dwarf: x1.3 with swords and bows, x1.0 with daggers, x0.85 with staffs. The tavern rolls race and class independently.",
 "Beast summons: the Despair spells of the Despair spells now call a beast the moment they hit (no more corpses): Hound of Huan, Beorn's Bear, Great Eagle, Mearas Steed and the Huorn. A summoner keeps one beast, the party at most 2 in a dungeon and 3 in a raid, and the call fades 25% of its HP per turn.",
 "Rare traits are random, open to every race, and can be changed with Evo23 Vials. Evo01, Evo12 and Evo34 Vials are gone. Cursed is now Ringbearer's Burden, Nocturnal is Starlit, Blessed is the Phial of Galadriel, Troll Blood is Kingsfoil, Dragon Blood is Mithril Weave and Intimidating is Strider's Presence.",
 "Classes follow the lore: the Death Knight, Demon and Balrog lines are closed to new heroes (heroes already in them can continue) and many classes were renamed (Burglar, Rangers, Rohan riders, Istari, Knights of Dol Amroth...). Two new lines: the Dwarven Mountain King (Guard): Storm Bolt, Thunder Clap and Avatar; and the Steward of Gondor (Knight): Banner of Gondor, Shield of Gondor and Return of the King.",
 "Expansion: 11 new dungeons and 4 new raids. Nine crossings now sit between the old regions (Elderwood, Witherbloom Hollow, Sha'huri Dunes, The Glass Flats, Ashen Field, The Pilgrims' Road, Gilded Capital, The Undercroft, Drowned Port, The Rime Fjord, Shattered Peaks, The Emberfrost Chasm, Hollow Deep, Quaking Grove, The Cinder Thicket, Burning Plains, Starfall Crater, Shifting City, The Mirror Quarter, Molten Valley). The route stays linear: each region opens its crossing, the crossing opens the next region at room 60. After The Deep Core: The Sunless Rift, The Hollow Crown and the finale, The Mirror Throne.",
 "New raids: The Rotroot Heart (Witherbloom Hollow, room 120), The Drowned Vault (The Undercroft, 120), The Fallen Observatory (Starfall Crater, 120) and The Mirror Throne (The Hollow Crown, 100; an epic raid, conquered once). Each boss drops a unique: Rotroot Circlet, Drowned Captain's Cutlass, Starfall Staff, Crown of Reflections.",
 "Every new zone has its own monsters (kin of both neighbours, scaled between them), two new materials, its own search events (traps, springs, curses, blessings) and a gear set to craft; the merchant sells it too. New achievements: Rotroot, Count Them All, Way Home, Sunless, The Hollow King.",
 "Doctrine as in the Android game: each hero earns its own Doctrine points (1 per 15 levels after tier 6); College quests raise the College level, and its Loyalty Points are shared by every hero of that doctrine.",
 "IGM Rework: the same world with a lighter levelling curve. The dungeon and raid order is the original one; monsters are 1.5x stronger in every dungeon and raid, experience, equipment and class levels are retuned.",
 "Levels: a class change now comes every 10 levels (class max level 10, 20, ... 90) and every level raises all three attributes like a Warcraft III hero (fractional gains, rounded down): the main stat +1 (sword Con, staff Int, bow Dex), the others +0.3 to +0.6 (sword: Dex 0.55, Int 0.6; staff: Con 0.6, Dex 0.3; bow: Con 0.6, Int 0.6; dagger: Dex 0.6, Con 0.4, Int 0.5). Experience per level is about 70% lower than before, so each class change (new skills) comes sooner. Promotions still need the class max level.",
 "Doctrine opens once a hero reaches tier 6 (after the level 50 promotion) and gives 1 point per 15 levels gained from there on. The points add up across promotions: promoting to the next tier resets the level to 1 but keeps the points already earned.",
 "Removed: Infinity Tower, Abyss Stones and Abyss points, endless dungeon depth, endless Ascension, Blight monsters and the wandering merchant's gift when searching.",
 "Kept from the Infinity build: Circle 2 content, the web 1.2.49-1.3.4 fixes, College as in the Android game, bulk sell, smaller item tiles, no automation, the performance work. Saves use a new key (igm_rework_save_v1): an Infinity save cannot be loaded because class levels changed.",
]
import json as _j
rep('${[sec("What\'s new in 1.2.48",[', '${[sec("IGM Rework",' + _j.dumps(NOTES, ensure_ascii=False) + '),sec("What\'s new in 1.2.48",[')

# ---- data: per-area factors (monster hp/damage and exp) live in the data file
rep('D.vec=raw.vectors??{},D}', 'D.vec=raw.vectors??{},D.rw=raw.rework??{},__installExt(),D}')

# ---- levels: exp curve about 40% lower per level (class max levels are doubled in the data), +1 main stat per level
rep('function expToNext(level,ascended){let dPow=Math.pow(level,1.4),x=Math.trunc((3+dPow)*10*dPow);',
    'function expToNext(level,ascended){let dPow=Math.pow(level/2,1.4),x=Math.max(5,Math.trunc((3+dPow)*10*dPow*.15));')
rep('let asc=ascMul(u),r=GROWTH.rate[s]??0,ups=', 'let asc=ascMul(u),r=__gw(u,s),ups=')
rep('return start(u.cls)+grow(u.cls,u.level)-bs(u.cls)}if(GROWTH.mode==="gc")', 'return start(u.cls)+grow(u.cls,u.level)-bs(u.cls)+Math.floor((()=>{let t=0,c=u.cls,l=u.level;for(;c;){t+=ups(c,l);let p=PARENT[c];l=p?D.advs[p].maxLevel:0;c=p}return t})()*__rg(u,s)+1e-9)}if(GROWTH.mode==="gc")')
rep('Math.floor(u.def.maxLevel/5)', 'Math.floor(u.def.maxLevel/10)', 2)
rep('pre=(t[k]??0)*a.def.maxLevel*st', 'pre=(t[k]??0)*(a.def.maxLevel/2)*st')
rep('canAscend(a){return!!a&&a.def.maxLevel>=45&&', 'canAscend(a){return!!a&&a.def.maxLevel>=90&&')
# Rework 0.8: doctrine opens at level 50, so ascension no longer resets the hero. It happens once, in place; Paragon ranks come from Intercession.
rep('canAscend(a){return!!a&&a.def.maxLevel>=90&&a.level>=a.def.maxLevel&&(!a.ascended||(a.paragon??0)<PARAGON.max)}', 'canAscend(a){return!1}')
rep('let paragon=a.ascended;this.interruptExploration(a.id);let to=this.ascendTarget(a);a.cls=to,a.def=D.advs[to],a.level=1,a.exp=0,a.ascended=!0,paragon&&(a.paragon=(a.paragon??0)+1);for(let s of SLOTS2)a[s]&&!this.canEquip(a,a[s],s)&&(this.addItem(a[s].id,1),a[s]=null);return a.weapon||(a.weapon=D.items[DEFAULT_WEAPON[a.def.weaponType]]??null),a.hp=maxHp(a),this.quests.seen||this.extractQuests(),this.world().ach("ASCENDED"),ok()}',
    'a.ascended=!0;return a.hp=maxHp(a),this.quests.seen||this.extractQuests(),this.world().ach("ASCENDED"),ok()}')
rep('Only a level 45 adventurer of a final class can ascend.', 'Only a level 90 hero of a final class can ascend, and only once.')
rep('row(D.advs[g.ascendTarget(a)]?.image,D.advs[g.ascendTarget(a)]?.name??"",`data-act="ascend" data-id="${a.id}"`,!0)', 'row(a.def.image,"Ascend",`data-act="ascend" data-id="${a.id}"`,!0)')
rep('Paragon 1 and 2: an ascended level 45 hero of a final class ascends again (Intercession). Base stats x1.5 after the ascension, then x1.61 at Paragon 1 and x1.74 at Paragon 2; each rank also gives +25% doctrine bonuses, +9% damage dealt and -8% damage taken. Tap the Paragon label in the hero dialog for the totals.', 'Intercession: one use per hero, +20% HP, Constitution, Dexterity and Intelligence on its own stats and traits (not gear or doctrine), gold border. There is no ascension and no Paragon.')
rep('Intercession ascends without resetting the level; on an ascended hero it gives the next Paragon rank, also without reset. The Paragon Writ was merged into it.', 'Ascension and Paragon were removed; Intercession now gives the +20% above.')
rep('Paragon: two ranks after the ascension (see Progression).', 'Intercession: +20% stats, once per hero (see Progression).')
rep('PARAGON={asc:1.5,mult:[1,1.07,1.16],step:.05,max:2,lp:0,crit:0,critDmg:0,dmg:.09,dr:.08,doc:.25}', 'PARAGON={asc:1.5,mult:[1],step:0,max:0,lp:0,crit:0,critDmg:0,dmg:0,dr:0,doc:0}')
rep('delete this.items.ParagonScroll),', 'delete this.items.ParagonScroll),__dropInter(this),')
rep('function makeAdv(cls,o={}){let def=D.advs[cls];', 'function makeAdv(cls,o={}){cls=__clsFix(cls);let def=D.advs[cls];')
rep('d.tier===9&&d.maxLevel===45&&', 'd.tier===9&&d.maxLevel===90&&')
rep('Math.trunc(a.def.maxLevel/5)))', 'Math.trunc(a.def.maxLevel/10)))')
rep('doctrinePoints(a){if(!a.ascended||a.doctrine.cls==="EmptyDoctrine")return 0;let ml=a.def.maxLevel,p=Math.trunc((Math.trunc((ml-5)*.5*Math.trunc(ml/5))+a.level)/15)+3+this.heroLP(a);',
    'doctrinePoints(a){if(!__docOK(a)||a.doctrine.cls==="EmptyDoctrine")return 0;let p=__docPts(a)+this.heroLP(a);')
rep('return!a||!a.ascended?fail("Only ascended adventurers can choose a doctrine.")', 'return!a||!__docOK(a)?fail("Doctrine opens at level 50, after the tier 5 promotion.")')
rep('function doctrineSlot(a){if(!a.ascended)return"";', 'function doctrineSlot(a){if(!__docOK(a))return"";')
rep('let hasDoc=a.ascended&&a.doctrine.cls!=="EmptyDoctrine",pts=hasDoc?Math.max(0,ctx.game.doctrinePoints(a)):0,chev=', 'let hasDoc=__docOK(a)&&a.doctrine.cls!=="EmptyDoctrine",pts=hasDoc?Math.max(0,ctx.game.doctrinePoints(a)):0,chev=')
rep('HERO_DLG={doctrine(){let a=ctx.game.advs.find(x=>x.id===Number(ui.oid));return!a||!a.ascended?', 'HERO_DLG={doctrine(){let a=ctx.game.advs.find(x=>x.id===Number(ui.oid));return!a||!__docOK(a)?')




# ---- expansion: new dungeons and raids (data: D.rw.ext, D.rw.raids2, D.rw.order, D.rw.raidOrder, D.rw.art)
OL = '"EnchantedForest","TheDesert","EternalBattlefield","TheGoldenCity","BlackwaterPort","FrostbitePeaks","ObsidianMines","TheSouthernGrove","BarrenWastelands","HiddenCityOfLarox","LostLands"'
rep('dungeonOrder(){return[' + OL + ']}difficulty(){let n=0;for(let id of this.dungeonOrder())', 'dungeonOrder(){return D.rw?.order??DUNGEON_ORDER}difficulty(){let n=0;for(let id of DUNGEON_ORDER)')
rep('let unlocked=DUNGEON_ORDER.filter(id=>g.areas[id]?.unlocked)', 'let unlocked=g.dungeonOrder().filter(id=>g.areas[id]?.unlocked)')
rep('<div class="bf ${a.action&&a.action.type===2?"":"march"}" style="${IMGS()["area_"+snake2(a.id)]?`--bg:url(${IMGS()["area_"+snake2(a.id)]});`:""}--s1:',
    '<div class="bf${__atn(a.id)} ${a.action&&a.action.type===2?"":"march"}" style="${__abg(a.id)}--s1:')
rep('<div class="dcard ${pet?"haspet":""}" data-open="area" data-id="${a.id}" style="--h:${hueOf(a.id)};${IMGS()["summary_"+snake2(a.id)]?`--bn:url(${IMGS()["summary_"+snake2(a.id)]})`:""}">',
    '<div class="dcard${__atn(a.id)} ${pet?"haspet":""}" data-open="area" data-id="${a.id}" style="--h:${hueOf(a.id)};${__abn(a.id)}">')
rep('${IMGS()[u.def.image]?`<img src="${IMGS()[u.def.image]}" alt="">`:`<b class="ltr">${esc(nameOf(u).slice(0,1))}</b>`}',
    '${__uimg(u.def.image)||`<b class="ltr">${esc(nameOf(u).slice(0,1))}</b>`}')
rep('case"status_party":this.bad(T("log_the_desert_finding_1"));', 'case"status_party":a.good?this.good(T(a.msg)):this.bad(T(a.msg??"log_the_desert_finding_1"));')
rep('this.good(T("log_enchanted_forest_finding_2").replace(/^"|"$/g,""));break;', 'this.good(T(a.msg??"log_enchanted_forest_finding_2").replace(/^"|"$/g,""));break;')
rep('key=(TRAP_TEXT[id]??[])[nth];', 'key=a.msg??(TRAP_TEXT[id]??[])[nth];')
rep('["THE_TOWER","The Tower","Conquer The Tower.",g=>g.raidCompleted("TheTower")]]',
    '["THE_TOWER","The Tower","Conquer The Tower.",g=>g.raidCompleted("TheTower")]]')
rep('.dcard.haspet { min-height: 142px; }', '.dcard.haspet { min-height: 142px; } .bf.tnt::after{content:"";position:absolute;inset:0;background:var(--tbg) center bottom/cover no-repeat;filter:var(--tf);z-index:-1;pointer-events:none} .dcard.tnt{isolation:isolate;background:hsl(var(--h) 30% 22%)} .dcard.tnt::before{content:"";position:absolute;inset:0;background:linear-gradient(90deg,#303030 30%,#30303000 85%),var(--tbn,none) right center/cover no-repeat;filter:var(--tf);z-index:-1;pointer-events:none}')

# ---- no wandering merchant gift, no Blight monsters, traps scale with the dungeon
rep('c2Event(){let r=rnd4();if(r<.3){', 'c2Event(){let r=.3+rnd4()*.7;if(r<.3){')
rep('function c2Mk(c){let v=C2VAR[c];return makeEnemy(v&&rnd4()<.35?v:c)}', 'function c2Mk(c){return makeEnemy(c)}')
rep('this.trapEncounter(key,a.stat,a.difficulty,a.damage,a.magic):this.trap(a)',
    'this.trapEncounter(key,a.stat,a.difficulty,Math.round(a.damage*__DF),a.magic):this.trap({...a,damage:Math.round(a.damage*__DF)})')

# ---- raids: The Tower opens when The Dire Descent is cleared; the others open through the unlocks in the data
rep('for(let id of C2X_RAID3){let a=D.areas[id];a&&(a.adventurersNumber=8,a.unlocks=[{area:"TheDireDescent",progress:7}])}let LL=D.areas.LostLands;LL&&(LL.unlocks=(LL.unlocks??[]).filter(u=>u.area!=="TheDireDescent").concat(C2X_RAID3.map(id=>({area:id,progress:100}))));D.areas.TheDireDescent&&(D.areas.TheDireDescent.unlocks=[])}',
    'for(let id of C2X_RAID3){let a=D.areas[id];a&&(a.adventurersNumber=8)}}')
rep('let LL=g.areas.LostLands,DD=g.areas.TheDireDescent;if(LL&&(LL.maxProgress>=100||DD?.unlocked))for(let id of C2X_RAID3)g.areas[id]&&(g.areas[id].unlocked=!0);',
    'let DD=g.areas.TheDireDescent;__towerOpen(g);')

# ================= Rework 0.3: races (replace the main trait), lore traits, vials =================
rep('TRAIT_MULT={BOOKWORM:{int:1.1},FERAL:{dex:1.1},BRUTE:{con:1.1},BOOKWORM_PLUS:{int:1.15},FERAL_PLUS:{dex:1.15},BRUTE_PLUS:{con:1.15}}',
    'RACES=["COMMON","HUMAN","ELF","DWARF"],RACE_PASS={COMMON:[],HUMAN:[],ELF:[],DWARF:[]},TRAIT_MULT={}')
rep('rare=(u,t)=>u.kind==="adv"&&u.traitRare===t,', 'rare=(u,t)=>u.kind==="adv"&&(u.traitRare===t||RACE_PASS[u.traitCommon]?.includes(t)===!0),')
rep('(u.kind==="adv"&&u.traitRare==="GIFTED"?base+(u.traitRarePlus?3:2):base)', '(rare(u,"GIFTED")?base+(__rp(u,"GIFTED")?3:2):base)')
rep('(rare(u,"REACTIVE")?u.traitRarePlus?.2:.1:0)', '(rare(u,"REACTIVE")?__rp(u,"REACTIVE")?.2:.1:0)')
rep('return rare(u,"EMPATHETIC")?v*(1+(u.traitRarePlus?.3:.2)):v}', 'return rare(u,"EMPATHETIC")?v*(1+(__rp(u,"EMPATHETIC")?.3:.2)):v}')
rep('return rare(u,"RUTHLESS")?v*(1+(u.traitRarePlus?.3:.2)):v}', 'return rare(u,"RUTHLESS")?v*(1+(__rp(u,"RUTHLESS")?.3:.2)):v}')
rep('(rare(u,"NIMBLE")?u.traitRarePlus?.18:.08:0)', '(rare(u,"NIMBLE")?__rp(u,"NIMBLE")?.18:.08:0)')
rep('(rare(u,"MINDFUL")?u.traitRarePlus?.2:.1:0)', '(rare(u,"MINDFUL")?__rp(u,"MINDFUL")?.2:.1:0)')
rep('rare(u,"TROLL_BLOOD")&&(r+=Math.round((Math.floor(u.def.maxLevel/10)+(u.ascended?9:0))*(u.traitRarePlus?2:1)))', 'rare(u,"TROLL_BLOOD")&&(r+=Math.round((Math.floor(u.def.maxLevel/10)+(u.ascended?9:0))*(__rp(u,"TROLL_BLOOD")?2:1)))')
rep('rare(u,"DRAGON_BLOOD")&&(r+=Math.round((Math.floor(u.def.maxLevel/10)+(u.ascended?9:0))*(u.traitRarePlus?2:1)))', 'rare(u,"DRAGON_BLOOD")&&(r+=Math.round((Math.floor(u.def.maxLevel/10)+(u.ascended?9:0))*(__rp(u,"DRAGON_BLOOD")?2:1)))')
rep('att.kind==="adv"&&att.traitRare==="FOCUSED"&&(hit+=att.traitRarePlus?.25:.15)', 'rare(att,"FOCUSED")&&(hit+=__rp(att,"FOCUSED")?.25:.15)')
# tavern: race and class are rolled independently (any class can be any race)
rep('let r=Math.random(),cls=r<.25?"Footman":r<.5?"Rogue":r<.75?"Archer":"Apprentice",rc=Math.random(),common=rc<2/15?"BOOKWORM":rc<4/15?"BRUTE":rc<6/15?"FERAL":null,rr=Math.random(),rare2=rr<RARE_TRAITS.length/70?RARE_TRAITS[Math.floor(rr*70)]:null;return rare2&&common&&rare2.replace("_PLUS","")===common&&(rare2=null),this.addGuest(cls,common,rare2)}',
    'let rc=Math.random(),common=rc<.3?"COMMON":rc<.5?"HUMAN":rc<.75?"ELF":"DWARF",r=Math.random(),cls=["Footman","Rogue","Archer","Apprentice"][Math.floor(r*4)],rr=Math.random(),rare2=rr<RARE_TRAITS.length/70?RARE_TRAITS[Math.floor(rr*70)]:null;return rare2&&RACE_PASS[common].includes(rare2)&&(rare2=null),this.addGuest(cls,common,rare2)}')
rep('this.addGuest("Footman",null)', 'this.addGuest("Footman","DWARF")', 2)
rep('this.addGuest("LightDisciple","BOOKWORM")', 'this.addGuest("LightDisciple","HUMAN")')
rep('this.addGuest("Archer","FERAL")', 'this.addGuest("Archer","ELF")')
rep('ALPHA_MAIN={type_sword:"BRUTE_PLUS",type_staff:"BOOKWORM_PLUS",type_bow:"FERAL_PLUS",type_dagger:"FERAL_PLUS"}', 'ALPHA_MAIN={type_sword:"DWARF",type_staff:"HUMAN",type_bow:"ELF",type_dagger:"ELF"}')
rep('ALPHA_MAIN[a.def.weaponType]??"BRUTE_PLUS"', 'ALPHA_MAIN[a.def.weaponType]??"DWARF"')
rep('traitCommon:"BRUTE",traitRare:"FOCUSED"', 'traitCommon:"HUMAN",traitRare:"GIFTED"')
# vials: Evo01 is gone, Evo12 upgrades the rare trait
rep('STORE_EXTRA={Evo01Vial:500,', 'STORE_EXTRA={')
rep('Evo12Vial:2500,', '')
rep('"EmberStrand","Evo01Vial","Evo12Vial"', '"EmberStrand"')
rep('"Intercession","ParagonScroll","Evo01Vial","Evo12Vial"', '"Intercession","ParagonScroll"')
rep('Evo01 and Evo23 Vials 500, Evo12 Vial and Intercession 2,500', 'Evo23 Vial 500 and Intercession 2,500')
_old = ('let MAIN=["BOOKWORM","BRUTE","FERAL"],base=String(a.traitCommon??"").replace("_PLUS","");if(itemId==="Evo01Vial"){if(!MAIN.includes(choice)||choice===a.traitCommon)return fail("Choose a different main trait.");if(a.traitRare===choice+"_PLUS")return fail(\'The rare trait is already its "+" version.\');a.traitCommon=choice}else if(itemId==="Evo12Vial"){if(!MAIN.includes(a.traitCommon))return fail(a.traitCommon?.endsWith("_PLUS")?\'The main trait is already "+".\':"The adventurer has no main trait yet (use an Evo01 Vial first).");if(a.traitRare===base+"_PLUS")return fail(\'The rare trait is already that "+" trait.\');a.traitCommon=base+"_PLUS"}else if(itemId==="Evo23Vial"||itemId==="Evo23Vial2"){')
rep(_old, 'if(itemId==="Evo23Vial"||itemId==="Evo23Vial2"){')
rep('a.traitRare=choice,a.traitRarePlus=!1}else if(itemId==="Evo34Vial"){if(!a.traitRare)return fail("The adventurer has no rare trait yet.");if(a.traitRarePlus)return fail(\'The rare trait is already "+".\');a.traitRarePlus=!0}else return fail("Not a vial.")',
    'if(RACE_PASS[a.traitCommon]?.includes(choice))return fail("Your race already grants that trait.");a.traitRare=choice,a.traitRarePlus=!1}else return fail("Not a vial.")')
rep('let main=id==="Evo01Vial",', 'let main=!1,')
rep('.filter(t=>t!==(main?a.traitCommon:a.traitRare)).map(t=>`<button class="grow trow"', '.filter(t=>t!==(main?a.traitCommon:a.traitRare)&&!RACE_PASS[a.traitCommon]?.includes(t)).map(t=>`<button class="grow trow"')
rep('["Evo01Vial","Evo23Vial","Evo23Vial2"].includes(ui.oid)', '["Evo23Vial","Evo23Vial2"].includes(ui.oid)')
rep('if(ui.oid==="Evo12Vial"||ui.oid==="Evo34Vial"){', 'if(!1){')
rep('return __collegeMigrate(this,s.quests),', 'return __collegeMigrate(this,s.quests),__raceMigrate(this),__purgeGone(this),')


# ================= Rework 0.4: Warcraft III attributes, extra attack, beast summons =================
# Strength: HP and regeneration. Agility: armor and attack speed (a chance to act twice). Intelligence already feeds mana regeneration.
rep('return uround((base+dv(u,DOC_STAT[s])+eq)*tm)}', 'return uround((base+__rb(u,s)+(s==="hp"?Math.floor(stat(u,"con")*HP_PER_STR):s==="def"?Math.floor(stat(u,"dex")*ARMOR_PER_AGI):0)+__aura(u,s)+dv(u,DOC_STAT[s])+eq)*tm)}')
rep('let r=dnum(u,"regeneration")+esum(u,"regeneration");return rare(u,"TROLL_BLOOD")', 'let r=dnum(u,"regeneration")+esum(u,"regeneration")+Math.floor(stat(u,"con")*REGEN_PER_STR);return rare(u,"TROLL_BLOOD")')
rep('["regeneration",`Regeneration: ${regeneration(a)}`]', '["regeneration",`Regeneration: ${regeneration(a)}`],["extra_attack",`Extra attack: ${Math.round(extraAttack(a)*100)}%`]')
# beasts answer the call the moment the spell lands (no more corpses)
rep('this.healingNova(),this.reanimate(u)}else if(u.isMinion)', 'this.healingNova()}else if(u.isMinion)')
rep('this.cast(caster)}}return targets}dodge(', 'this.cast(caster)}}if(caster.kind==="adv"&&/^ACTIVE_CURSE/.test(caster.def.active))for(let t of targets)t.hp>0&&this.reanimate(t);return targets}dodge(')

DH = os.path.basename(glob.glob(os.path.join(D,'..','data-*.json'))[0])[5:13]
rep('data-8ac66a83.json', 'data-'+DH+'.json', 2)
# Rework 0.8c: Ascension removed (stat growth already outweighs it): no x1.5 base stats, no doubled potion cap
rep('ascMul=u=>u.ascended?(PARAGON.asc??1.5)*(PARAGON.mult?.[u.paragon??0]??Math.pow(1+PARAGON.step,u.paragon??0)):1', 'ascMul=u=>1')
rep('if(!a.ascended)return Math.trunc(pre+1e-9);', 'return Math.trunc(pre+1e-9);')
rep('"Ascension needs x1.5 experience per level (original x2).",', '')
# Rework 0.8d: Intercession = one-time +20% HP/Con/Dex/Int per hero (gold border via the old "ascended" flag)
rep('return uround((base+__rb(u,s)+(s==="hp"?Math.floor(stat(u,"con")*HP_PER_STR)', 'return uround((__ic(u,s,base+__rb(u,s))+(s==="hp"?Math.floor(stat(u,"con")*HP_PER_STR)')
rep("""a.ascended?(a.paragon??0)>=PARAGON.max?fail(`Paragon ${PARAGON.max} is the highest rank.`):(a.paragon=(a.paragon??0)+1,a.hp=maxHp(a),this.removeItem("Intercession",1),ok()):(a.ascended=!0,a.hp=maxHp(a),this.removeItem("Intercession",1),this.quests.seen||this.extractQuests(),ok())""",
    """a.ascended?fail("This hero already used an Intercession."):(a.ascended=!0,a.hp=maxHp(a),this.removeItem("Intercession",1),this.quests.seen||this.extractQuests(),ok())""")
rep("""ask(ad?.ascended?`${ad.nick} gains Paragon ${(ad.paragon??0)+1} without resetting the level?`:`Ascend ${ad?.nick??""} without resetting the level?`,()=>{let was=ad?.ascended;res(g.useIntercession(adv),was?"Paragon rank gained.":"Ascended!")""",
    """ask(`Use Intercession on ${ad?.nick??""}?\\n\\n+20% to the hero's own HP, Constitution, Dexterity and Intelligence (base, level growth, potions and traits; gear and doctrine are not boosted). One use per hero.`,()=>{res(g.useIntercession(adv),"Intercession granted!")""")
# pic() must understand tinted image keys (key~r..s..b..), otherwise tinted classes lose their picture in the promotion list
rep('pic=(name,cls="")=>IMGS()[name]?`<img class="${cls}" src="${IMGS()[name]}" alt="">`:""', 'pic=(name,cls="")=>{let k=String(name).split("~")[0],src=IMGS()[k],tf=String(name).includes("~")?__tf(name):"";return src?`<img class="${cls}" src="${src}"${tf?` style="filter:${tf}"`:""} alt="">`:""}')
# mobile frame: fixed-size shell, only #view scrolls (no page-level scroll / rubber-band into the dark background)
FRAME_CSS = """<style id="rw-frame">
html:has(body:not(.desk)){height:100%;overflow:hidden;overscroll-behavior:none;scrollbar-gutter:auto;background:#151515}
body:not(.desk){height:100vh;height:100dvh;min-height:0;overflow:hidden;overscroll-behavior:none;display:flex;flex-direction:column}
body:not(.desk) .top{position:relative;flex:none}
body:not(.desk) #tutorial{flex:none;width:100%;box-sizing:border-box}
body:not(.desk) main#view{flex:1 1 auto;min-height:0;width:100%;box-sizing:border-box;overflow-y:auto;overflow-x:hidden;overscroll-behavior-y:contain;-webkit-overflow-scrolling:touch}
</style>
</head>"""
rep('</head>', FRAME_CSS)
rep('let y=scrollY;morph($("#view"),vh),ui.lastView=vh,scrollY!==y&&scrollTo(0,y)', 'let vw=$("#view"),y=vw.scrollTop;morph(vw,vh),ui.lastView=vh,vw.scrollTop!==y&&(vw.scrollTop=y)')
open(os.path.join(D,'..','index.html'), 'w', encoding='utf-8').write(s)
print('ok', len(s))

rep('TEST_CODES=new Set(["zephyr",', 'TEST_CODES=new Set(["squad","squadmax","zephyr",')

rep('let xa=dv(u,"extraAttackChance");return xa>0&&rnd4()<xa*.01&&keys.push("EXTRA_ATTACK")', 'let xa=dv(u,"extraAttackChance")+extraAttack(u)*100;return xa>0&&rnd4()<xa*.01&&keys.push("EXTRA_ATTACK")')

rep('+dv(u,"bonusManaRegen")+(u.def.manaBonus??0)}', '+dv(u,"bonusManaRegen")+__brill(u)+(u.def.manaBonus??0)}')
rep('this.dealDamage(a,targets[0],null,null),a.def.staticChain', 'this.dealDamage(a,targets[0],null,null),__bash(this,a,targets[0]),a.def.staticChain')
