#!/usr/bin/env python3
"""Build IGM Infinity index.html from the original port (orig.html) by exact, asserted replacements."""
import re, sys, os
D = os.path.dirname(os.path.abspath(__file__))
s = open(os.path.join(D,'base-circle2-c2-0.29.html'), encoding='utf-8').read()
mod = open(os.path.join(D,'infinity_module.js'), encoding='utf-8').read()

def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count:
        sys.exit(f'pattern count {n} != {count}: {old[:90]!r}')
    s = s.replace(old, new)

# ---- identity
rep('<title>Idle Guild Master: Circle 2', '<title>IGM Infinity')
rep('content="Guild Master">', 'content="IGM Infinity">')
rep('var SAVE_KEY="igm_web_save_v1",SAVE_VERSION=1,', mod + 'var SAVE_KEY="igm_infinity_save_v1",SAVE_VERSION=1,')
rep('g.storage.removeItem("igm_web_save_v1")', 'g.storage.removeItem(SAVE_KEY)')
rep('WEB_VERSION="C2-0.29 (base 1.2.48 (2026-11-16))"', 'WEB_VERSION="Infinity 0.2 (2026-11-30): Circle 2 C2-0.29 + web 1.3.4 fixes"')
rep('${[sec("What\'s new in 1.2.48",[',
    '${[sec("IGM Infinity",["Endless dungeons: after a dungeon reaches room 250, every further 250 rooms opens the next depth. Monster HP and damage +15% per depth; experience x(2 - 0.9^(depth-1)), at most x2. A wipe with Deeper ON returns to the last checkpoint (depth 1, 5, 10, ...); with Deeper OFF you stay on the depth you chose. Any wipe restarts the current run of rooms from 0. Pick the depth and switch Deeper ON/OFF in the team screen.","Abyss Stones: from depth 2 monsters may drop them (see the last line).","Raid items in deep dungeons: from depth 10 each monster has a 0.05% chance to drop an item of the raids that dungeon unlocks.","Infinity Tower: appears when 3 dungeons are cleared (room 250). 25 rooms per floor; each floor draws its rooms from a random cleared dungeon, scaled up to your hardest cleared dungeon, then +15% per floor (every 10th floor +50% more). Checkpoint every 5 floors. Rewards: experience of the hardest cleared dungeon (up to x2), Abyss Stones, from floor 10 a 20% chance per floor of a raid item, 50 gems the first time each 10th floor is cleared.","Abyss points: in the adventurer window spend Abyss Stones to add permanent points to the main stat (sword Con, staff Int, bow and dagger Dex). The first 10 points cost 10 stones each, the next 10 cost 20 each, the next 10 cost 30 each, and so on. Points stay through Ascension; dismissing the adventurer or drinking a Potion of Rejuvenation removes them and the stones are not returned. Raid items can no longer be upgraded; stones spent on that earlier are refunded.","Endless Ascension replaces Paragon: a level 45 final-class hero can always ascend again. Ascension K: every level above the previous class maximum gives +(1 + 0.5 x K) to the main stat (sword Con, staff Int, bow and dagger Dex); the bonus is kept forever. Experience per level is the same as before ascending (no x1.5). Old Paragon ranks become Ascension counts; their stat multipliers are removed.","Abyss Stones drop at about 10% of version 0.1 (per monster 0.1% per depth above 1, at most 2.5%; finishing depth d gives d/10 stones on average; a tower floor gives (1 + floor/5)/10 on average).","Built on Circle 2 (C2-0.29): daily dungeon affixes, Blight monsters, search events and gifts, Journal, Report, Collection, Weekly rule, Challenges and records, Rebirth and the Circle 1 legacy bonus are all here. Endless Ascension replaces Paragon.","College works as in the original Android game: College quests are shared by each doctrine, their stars raise that College level, and every ascended adventurer of the doctrine gets the College level as Loyalty Points (up to 10), also right after switching doctrine. Refreshing quests costs 100 + 10 gems per adventurer with a doctrine, at most 250. Per-adventurer quest progress from older saves is moved into its College (the higher level is kept).","Circle 2 automation (auto collect, sell, craft, equip, potions and recall) is removed.","Raid order: Sleeping Planet opens at room 150 of Hidden City of Larox; Kaunis at room 100 and The Dire Descent at room 150 of Lost Lands; The Tower after The Dire Descent is completed.","Web 1.2.49 to 1.3.4 fixes added on top of Circle 2: Elemental Blast for the Elemental Adept and Magus, four tier-6 choices for the Elemental Magus, six recipe fixes, weapon and armor kind labels in the item window, no 1-gem offers of lost raid uniques, a pet set free or merged after hatching returns to the egg window, the click after a CLOSE tap is always ignored, and a window that falls back to the one it came from (selling, crafting, used-up potion, Geode or Egg, vial, promotion, pet and recipe windows) no longer leaves a copy behind, so one CLOSE is enough.","Performance: about 2.4x faster start (sprite recolouring runs in parallel), offline catch-up about 45% faster for a week away and 2x faster for a day, about half the CPU while a dungeon or battle window is open (progress bars redraw 20 times a second instead of every frame). Gameplay results are unchanged.","Storage, Merchant and loot windows: item tiles are about 24% smaller (52 px), five per row on a phone.","Report window: the footer buttons (Refresh, Journal, Close) now fit narrow phone screens.","Saves are separate from Idle Guild Master (key igm_infinity_save_v1). Move a save with Export / Import."]),sec("What\'s new in 1.2.48",[')

# ---- data
rep('D.vec=raw.vectors??{},D}', 'D.vec=raw.vectors??{},__infData(D),D}')

# ---- experience and ascension
rep('ASC_EXP=1.5', 'ASC_EXP=1')
rep('u.exp>=need&&(u.level++,u.exp=0,u.hp=maxHp(u))',
    'u.exp>=need&&(u.level++,u.cyc&&u.level>__pmax(u.cls)&&(u.flat=(u.flat||0)+1+.5*u.cyc),u.exp=0,u.hp=maxHp(u))')
rep(';let eq=esum(u,EQ_KEY[s]);', ';(u.flat||u.sp)&&s===__main(u)&&(base+=Math.floor(u.flat||0)+(u.sp||0));let eq=esum(u,EQ_KEY[s]);')
rep('canAscend(a){return!!a&&a.def.maxLevel>=45&&a.level>=a.def.maxLevel&&(!a.ascended||(a.paragon??0)<PARAGON.max)}',
    'canAscend(a){return!!a&&a.def.maxLevel>=45&&a.level>=a.def.maxLevel}')
rep('a.ascended=!0,paragon&&(a.paragon=(a.paragon??0)+1)', 'a.cyc=paragon?(a.cyc||1)+1:1,a.ascended=!0')
rep('a.ascended?(a.paragon??0)>=PARAGON.max?fail(`Paragon ${PARAGON.max} is the highest rank.`):(a.paragon=(a.paragon??0)+1,',
    'a.ascended?(a.cyc=(a.cyc||1)+1,')
rep('(a.ascended=!0,a.hp=maxHp(a),this.removeItem("Intercession",1)', '(a.ascended=!0,a.cyc=1,a.hp=maxHp(a),this.removeItem("Intercession",1)')
rep('paragon:a.paragon??0,traitRarePlus:!!a.traitRarePlus}', 'paragon:0,cyc:a.cyc??0,flat:a.flat??0,sp:a.sp??0,traitRarePlus:!!a.traitRarePlus}')
rep('let mk=o=>makeAdv(o.cls,o);', 'let mk=o=>Object.assign(makeAdv(o.cls,o),{cyc:o.cyc??(o.ascended?1+(o.paragon??0):0),flat:o.flat??0,sp:o.sp??0,paragon:0});')
rep('for(let a of this.advs)(a.paragon??0)>PARAGON.max&&(a.paragon=PARAGON.max);', '')
# UI texts for ascension
rep('${a.paragon?`<span class="pg">P${a.paragon}</span>`:""}', '${(a.cyc??0)>1?`<span class="pg">A${a.cyc}</span>`:""}')
rep('${a.paragon?` ${hhb("paragon","orange",`Paragon ${a.paragon}`)}`:""}',
    '')
rep('if(id==="Intercession"&&a.ascended&&(a.paragon??0)>=PARAGON.max)return"";', '')
rep('a.ascended?`P${a.paragon??0}`:`L${a.level}`', 'a.ascended?`A${a.cyc||1}`:`L${a.level}`')
rep('${ad.nick} gains Paragon ${(ad.paragon??0)+1} without resetting the level?', '${ad.nick} gains Ascension ${(ad.cyc||1)+1} without resetting the level?')
rep('${ad?.nick??""} gains Paragon ${(ad?.paragon??0)+1} without resetting the level?', '${ad?.nick??""} gains Ascension ${(ad?.cyc||1)+1} without resetting the level?')
rep('"Paragon rank gained."', '"Ascension gained."', 2)
m = re.search(r'let msg=ad\.ascended\?`Reach Paragon.*?\(max rank \$\{PARAGON\.max\}\)\.`:', s, re.S)
assert m, 'ascend msg'
s = s[:m.start()] + ('let msg=ad.ascended?`Ascend ${ad.nick} again (Ascension ${(ad.cyc||1)+1})?\n\nThey will revert to a ${D.advs[g.ascendTarget(ad)].name} at level 1 '
    '(gear, traits, potions, doctrine and the +${Math.floor(ad.flat||0)} bonus stats are kept). From now on every level above the previous class maximum gives +${1+.5*((ad.cyc||1)+1)} ${__main(ad).toUpperCase()}.`:') + s[m.end():]

# ---- Abyss points (stones raise the main stat of an adventurer)
rep('esum=(u,k)=>equip(u).reduce((s,e)=>s+(typeof e.stats?.[k]=="number"?e.stats[k]:0),0)',
    '__es1=(e,k)=>{if(!e)return 0;let v=e.stats?.[k];return typeof v=="number"?v:0},esum=(u,k)=>u.kind==="adv"?__es1(u.weapon,k)+__es1(u.armor,k)+__es1(u.accessory,k):0')
rep('dungeonOrder(){return[',
    'addStonePoints(id,n){let a=this.advs.find(x=>x.id===id);if(!a)return fail("Not found.");let got=0;for(;got<n;){let c=__spCost(a.sp||0);if((this.items.AbyssStone??0)<c)break;this.removeItem("AbyssStone",c),a.sp=(a.sp||0)+1,got++}return got?ok():fail(`You need ${__spCost(a.sp||0)} Abyss Stones.`)}dungeonOrder(){return[')
rep('\n      <div class="slots">${slot("weapon","Weapon")}', '\n      ${__spHtml(a,isG)}<div class="slots">${slot("weapon","Weapon")}')
rep('case"send":{let sel=', 'case"spAdd":res(g.addStonePoints(Number(b.dataset.id),Number(b.dataset.n)),"Point added."),render();break;case"send":{let sel=')
rep('a.cls=root,a.def=D.advs[root],a.level=1,a.exp=0;', 'a.cls=root,a.def=D.advs[root],a.level=1,a.exp=0,a.sp=0;')
rep('ask(S2("dismiss_dialog_body",ad.def.name+" "+ad.nick)+(area?', 'ask(S2("dismiss_dialog_body",ad.def.name+" "+ad.nick)+(ad.sp?`\\n\\nThis adventurer has ${ad.sp} Abyss points. They are lost with the adventurer and the stones are not returned.`:"")+(area?')
rep('let r=g.drinkPotion(Number(b.dataset.adv),ui.oid);res(r),', 'if(ui.oid==="PotionOfRejuvenation"){let adv=Number(b.dataset.adv),ad=g.advs.find(x=>x.id===adv),pid=ui.oid;if(ad?.sp){ask(`${ad.nick} has ${ad.sp} Abyss points. Drinking the potion removes them and the stones are not returned. Continue?`,()=>{res(g.drinkPotion(adv,pid)),g.items[pid]>0||(ui.dlg="storage"),render()},S2("yes"));break}}let r=g.drinkPotion(Number(b.dataset.adv),ui.oid);res(r),')

# ---- game state
rep('this.areas={};for(let def of Object.values(D.areas)){let a=new Area(def,this.world());a.unlocked=def.id==="EnchantedForest",a.tries=!0,this.areas[def.id]=a}',
    'this.__ur=0,this.areas={};for(let def of Object.values(D.areas)){let a=new Area(def,this.world());a.G=this,a.unlocked=def.id==="EnchantedForest",a.tries=!0,this.areas[def.id]=a}')
rep('drops:a.drops};return{version:SAVE_VERSION,', 'drops:a.drops,depth:a.depth??1,maxDepth:a.maxDepth??1,deep:a.deep!==!1,lap:a.lap??0,srcId:a.srcId??null,gemFloor:a.gemFloor??0};return{version:SAVE_VERSION,ur:this.__ur??0,')
rep('petId:st.petId??null,drops:st.drops})', 'petId:st.petId??null,drops:st.drops,depth:st.depth??1,maxDepth:st.maxDepth??1,deep:st.deep!==!1,lap:st.lap??0,srcId:st.srcId??null,gemFloor:st.gemFloor??0})')
rep('this.reset();let mk=', 'this.reset(),this.__ur=(s.ur??0)+Object.values(s.upg??{}).reduce((t,n)=>t+INF.upgCost*n*(n+1)/2,0);let mk=')

# ---- area engine
rep('this.ps=null,this.script=SCRIPTS[def.id]??null}', 'this.ps=null,this.script=SCRIPTS[def.id]??null,this.depth=1,this.maxDepth=1,this.deep=!0,this.lap=0,this.srcId=null,this.gemFloor=0}')
rep('tick(){if(this.exploringIds.length){', 'tick(){__setScale(this);try{return this.__tick()}finally{__MF=1,__EF=1}}__tick(){if(this.exploringIds.length){')
rep('function makeEnemy(cls){let def=D.enemies[cls];if(!def)throw new Error("No enemies "+cls);', 'function makeEnemy(cls){let def=D.enemies[cls];if(!def)throw new Error("No enemies "+cls);def=__scaleDef(def);')
rep('rollEnemies(force){let r=rnd4()*1e3', 'rollEnemies(force){if(this.id==="InfinityTower")return __towerRoll(this);let r=rnd4()*1e3')
rep('incrementProgress(){if(this.c2Boost>0&&this.c2Boost--,', 'incrementProgress(){if(this.id==="InfinityTower")return __towerStep(this);if(this.isDungeon&&this.progress>=MAX_PROGRESS&&__deepStep(this),__towerUnlock(this),this.c2Boost>0&&this.c2Boost--,')
rep('case ACTION.RESPAWN:this.recap.wipes++,', 'case ACTION.RESPAWN:__onWipe(this),this.recap.wipes++,')
rep('anyDrop||this.log(T("log_no_drops")),this.corpses=[]}', 'anyDrop=__infLoot(this,logDrop)||anyDrop,anyDrop||this.log(T("log_no_drops")),this.corpses=[]}')

# ---- area UI
rep('${bar("act",areaPct(a))}', '${__depthLine(a)}${bar("act",areaPct(a))}')
rep('<b class="dn">${esc(a.def.name)}</b>', '<b class="dn">${esc(a.def.name)}${a.id==="InfinityTower"?` · F${a.depth||1}`:(a.depth||1)>1?` · D${a.depth}`:""}</b>')
rep('<div class="team">${slots}</div>${petBtn}', '<div class="team">${slots}</div>${petBtn}${__depthPick(a)}')
rep('case"send":{let sel=', 'case"infDepth":{let a=g.areas[id];if(!a||a.exploringIds.length)break;let st=__depthSteps(a),i=Math.max(0,st.indexOf(a.depth||1));i=Math.max(0,Math.min(st.length-1,i+Number(b.dataset.d))),a.depth=st[i],a.lap=0,a.id==="InfinityTower"&&(a.progress=0,__pickSrc(a)),render();break}case"infDeep":{let a=g.areas[id];a&&(a.deep=a.deep===!1,render());break}case"upgItem":res(g.upgradeItem(id),"Item upgraded."),render();break;case"send":{let sel=')

# ---- Circle 2 integration: no automation
rep('function c2xAutoMW(g){let A=g.c2x?.auto;return!!A&&(A.sell>0||A.craft)}', 'function c2xAutoMW(g){return!1}')
rep('(c2xTwS(g),c2xAuto(g))', 'c2xTwS(g)')
rep('let N=x.auto.retreat;N>0&&a.isDungeon&&s.wsk>=N&&!a.terminationRequested&&(a.terminationRequested=!0,s.wsk=0,s.wm=a.maxProgress,c2xJ(g,"retreat",`Team recalled from ${c2xNm(a.id)} after ${N} wipes in a row.`))}', '}')
rep("""${it("⚙️","Automation",'data-open="c2auto"')}""", '')
rep('; automation (Menu → Automation) keeps running while you are away.', '.')
rep('${x.auto.collect?" (auto-collect is on)":""}', '')
rep('stuck teams, auto-recalls, rewards', 'stuck teams, rewards')
rep('auto:{collect:!0,sell:0,craft:!1,equip:!1,drink:!1,retreat:5}', 'auto:{collect:!1,sell:0,craft:!1,equip:!1,drink:!1,retreat:0}')
rep('x.auto={...d.auto,...x.auto},', 'x.auto={...d.auto},')

# ---- raid unlock order: Sleeping Planet after Hidden City (D10), Kaunis and The Dire Descent after Lost Lands (D11), The Tower after The Dire Descent
rep('for(let id of C2X_RAID3){let a=D.areas[id];a&&(a.adventurersNumber=8,a.unlocks=[{area:"TheDireDescent",progress:7}])}let LL=D.areas.LostLands;LL&&(LL.unlocks=(LL.unlocks??[]).filter(u=>u.area!=="TheDireDescent").concat(C2X_RAID3.map(id=>({area:id,progress:100}))));D.areas.TheDireDescent&&(D.areas.TheDireDescent.unlocks=[])}',
    'for(let id of C2X_RAID3){let a=D.areas[id];a&&(a.adventurersNumber=8,a.unlocks=[])}let HC=D.areas.HiddenCityOfLarox,LL=D.areas.LostLands,DD=D.areas.TheDireDescent,nr=l=>(l??[]).filter(u=>!C2X_RAID3.includes(u.area)&&u.area!=="TheDireDescent");HC&&(HC.unlocks=nr(HC.unlocks).concat([{area:"SleepingPlanet",progress:150}])),LL&&(LL.unlocks=nr(LL.unlocks).concat([{area:"Kaunis",progress:100},{area:"TheDireDescent",progress:150}])),DD&&(DD.unlocks=[{area:"TheTower",progress:7}])}')
rep('let LL=g.areas.LostLands,DD=g.areas.TheDireDescent;if(LL&&(LL.maxProgress>=100||DD?.unlocked))for(let id of C2X_RAID3)g.areas[id]&&(g.areas[id].unlocked=!0);',
    'let A=g.areas,HC=A.HiddenCityOfLarox,LL=A.LostLands,DD=A.TheDireDescent;HC&&HC.maxProgress>=150&&A.SleepingPlanet&&(A.SleepingPlanet.unlocked=!0),LL&&LL.maxProgress>=100&&A.Kaunis&&(A.Kaunis.unlocked=!0),LL&&LL.maxProgress>=150&&DD&&(DD.unlocked=!0),DD&&(g.raidCompleted?.("TheDireDescent")||DD.epicCleared)&&A.TheTower&&(A.TheTower.unlocked=!0);')
rep('"SleepingPlanet","Kaunis","TheTower","TheDireDescent"]', '"SleepingPlanet","Kaunis","TheDireDescent","TheTower"]', 2)

# ---- web 1.3.2 / 1.3.4 fixes on the Circle 2 base
rep('<div class="itype">${esc(String(it.type).toUpperCase())}</div>', '<div class="itype">${esc(itemTypeLabel(it))}</div>')
rep('for(let u of missingUniques(g))special.push(offer(u,1,1,!0));', '')
rep('this.merchant=s.merchant??this.merchant,', 'this.merchant=s.merchant??this.merchant,this.merchant.special=(this.merchant.special??[]).filter(o=>!(UNIQUES.includes(o.item)&&o.price<=1)),')

# ---- web 1.2.55 / 1.2.58 window fixes on the Circle 2 base
rep('km.hidden=!ctx.game.msgs.toShow.length),renderModal(),', 'km.hidden=!ctx.game.msgs.toShow.length),renderModal(),ui.dlg&&ui.stack?.length){let plain2=["storage","merchant","workshop","market","tavern","shelter","bestiary","quarters","quests","achievements","settings","help","recall","drawer"],k=ui.stack.map(x=>x.dlg===ui.dlg&&(plain2.includes(x.dlg)||String(x.oid??"")===String(ui.oid??""))).lastIndexOf(!0);k>=0&&(ui.stack.length=k)}if(')
rep('foot:`${btn("reportNew",null,"Since then")}<button class="tx lft" data-open="c2journal">JOURNAL</button>`', 'foot:`<button class="tx lft" data-c2x="reportNew">REFRESH</button><button class="tx lft" data-open="c2journal">JOURNAL</button>`')
rep('function closeDlg(){', 'function petGone(){let top=ui.stack?.[ui.stack.length-1];top?.dlg==="item"&&ui.keepItem===top.oid?(ui.stack.pop(),ui.dlg="item",ui.oid=top.oid,ui.okind=top.okind):(ui.dlg="shelter",ui.stack=[]),ui.back=null}function closeDlg(){')
rep('res(g.mergePet(src.id,dst.id))&&(ui.dlg="shelter",ui.stack=[]),render()', 'res(g.mergePet(src.id,dst.id))&&petGone(),render()')
rep('res(g.mergePet(advId,tgt)),ui.dlg="shelter",render()', 'res(g.mergePet(advId,tgt))&&petGone(),render()')
rep('res(g.freePet(advId)),ui.dlg="shelter",render()', 'res(g.freePet(advId)),petGone(),render()')
rep('ui.pressing=!0;', 'ui.swallow=!1,ui.pressing=!0;')
rep('(ui.tapAt=performance.now(),', '(ui.swallow=!0,')
rep('if(ui.tapAt&&performance.now()-ui.tapAt<350){ui.tapAt=0;return}', 'if(ui.swallow){ui.swallow=!1;return}')

# ---- College as in the APK: shared College quests and stars per doctrine; every hero of a doctrine gets that College's level as LP
rep('PER_HERO=!0', 'PER_HERO=!1')
rep('heroLP(a){return this.quests.hero[a.id]?.level??0}', 'heroLP(a){return a.ascended&&a.doctrine?Math.min(MAX_LP,this.doctrineLP(a.doctrine.cls)):0}')
rep('syncQuests(){this.quests.syncHeroes(this.advs,this.difficulty())}', 'syncQuests(){this.quests.hero={}}')
rep('return docs.some(a=>this.heroLP(a)<10)||new Set(docs.map(a=>D.doc.doctrines[a.doctrine.cls]?.lp).filter(Boolean)).size<8?Math.min(250,docs.length*10+100):100}', 'return Math.min(250,docs.length*10+100)}')
rep('return this.syncQuests(),!0}save(){', 'return __collegeMigrate(this,s.quests),this.syncQuests(),!0}save(){')
rep('for(let h of Object.values(g.quests.hero))h.level=10,h.progress=0,n++;return`${n} adventurers set to 10 LP.`', 'for(let d of DOCTRINES)g.quests.lp[d].level=10,g.quests.lp[d].progress=0,n++;return`${n} colleges set to 10 LP.`')
i0 = s.count('x')  # placeholder

_a = 'colleges=DOCTRINES.map(d=>{let heroes=g.advs.filter(a=>Q2.hero[a.id]&&Q2.hero[a.id].doc===d);'
_b = '}).join("");return{title:S2("dialog_quests_title"),foot,body:'
assert s.count(_a) == 1, 'colleges start'
_i = s.find(_a); _j = s.find(_b, _i); assert _j > _i, 'colleges end'
s = s[:_i] + 'colleges=DOCTRINES.map(d=>{let l=Q2.lp[d],qs=Q2.lists[d]??[],hs=g.advs.filter(a=>a.ascended&&D.doc.doctrines[a.doctrine?.cls]?.lp===d);if(!qs.length&&!hs.length&&!l.level)return"";let max=l.level>=MAX_LP;return`<div class="o-qgrp"><div class="o-qhead"><b>${esc(S2("quest_group_name_college_of_"+d.toLowerCase()))}</b> <b class="o-qlp ${max?"o-ascn":"brass"}">${esc(S2("dialog_quests_lp_formatted",l.level))}</b></div><div class="o-qprog ${max?"o-ascn":""}">${esc(max?S2("max"):S2("dialog_quests_progress_formatted",starsToNext(l.level)-l.progress))}</div>${hs.length?`<div class="o-qhero"><span class="o-qhn"><small>${hs.map(a=>esc(a.nick)).join(", ")}</small></span></div>`:""}${qs.map(q=>questCard(q,stars(STAR_REWARD[q.rarity]),q.key,!1)).join("")}</div>`' + s[_j:]

# ---- smaller item tiles in Storage and the loot window (68px -> 52px, about -24%)
rep('<style>.c2x h3{', '<style>.dlg.d-storage .glist .igrid,.dlg.d-storage .igrid,.dlg.d-merchant .glist .igrid,.dlg.d-merchant .igrid,.dlg.d-loot .itiles.loot{grid-template-columns:repeat(auto-fill,52px);gap:8px 6px;justify-content:space-between}.dlg.d-storage .igrid .itile,.dlg.d-merchant .igrid .itile,.dlg.d-loot .itiles.loot .itile{width:52px;height:52px;border-radius:10px}.dlg.d-storage .itile i,.dlg.d-merchant .itile i,.dlg.d-loot .itile i{font-size:var(--fs-xs);right:4px;bottom:1px}.dlg.d-storage .itile .star,.dlg.d-merchant .itile .star{width:12px;height:12px;top:3px;right:3px}.dlg .eqrow{min-height:84px}.dlg .eqrow .qi{width:84px}.c2x h3{')

# ---- no auto hatch / auto feed on collecting loot (as in the original game)
rep('collectDrops(areaId){let a=this.areas[areaId],favs=this.pets.filter(p=>p.favourite),tg=favs.length?favs:this.pets,feedPower=0,left=[],took=[];', 'collectDrops(areaId){let a=this.areas[areaId],favs=this.pets.filter(p=>p.favourite),tg=favs,feedPower=0,left=[],took=[];')
rep('if(it?.type==="egg"){while(n>0&&this.pets.length<cap.shelter(this)){let id=this.pets.reduce((m,p)=>Math.max(m,p.id),-1)+1,pet=hatch(d.id,id);if(!pet)break;this.pets.push(pet),n--}}else if(isFood&&tg.length){', 'if(isFood&&tg.length){')
rep('"Circle 2 automation (auto collect, sell, craft, equip, potions and recall) is removed."', '"Circle 2 automation (auto collect, sell, craft, equip, potions and recall) is removed. Collecting loot no longer hatches eggs by itself (they go to storage) and food only feeds your favourite pets, which needs the Auto Feed upgrade, as in the original game."')

# ---- Double Accessory and dismiss
rep('{let v=u.accessory.stats?.[EQ_KEY[s]];typeof v=="number"&&(eq+=v)}', 'eq+=__es1(u.accessory,EQ_KEY[s]);')
rep('this.dismissed.unshift({...this.serializeAdv(a),t:Date.now()})','this.dismissed.unshift({...this.serializeAdv(a),sp:0,t:Date.now()})')
rep('tickOnce(){this.lastAccess=Date.now(),', 'tickOnce(){this.__ur>0&&(this.items.AbyssStone=(this.items.AbyssStone??0)+this.__ur,this.__ur=0),this.lastAccess=Date.now(),')

# ---- redeem code chest20k: loot chest holds 20,000 items instead of 2,000
rep('chestFull(){return this.drops.reduce((s,d)=>s+d.n,0)>=2e3}', 'chestCap(){return this.G?.redeemed?.includes("chest20k")?2e4:2e3}chestFull(){return this.drops.reduce((s,d)=>s+d.n,0)>=this.chestCap()}')
rep('GIFT_CODES={devtools(g){', 'GIFT_CODES={chest20k(g){return"Loot chests now hold 20,000 items instead of 2,000."},devtools(g){')
rep('<button class="chest ${tot>=2e3?"full":""}"', '<button class="chest ${tot>=a.chestCap()?"full":""}"')
rep('${pic(tot>=2e3?"loot_chest_full":"loot_chest")||""}<small>${tot}/2k</s', '${pic(tot>=a.chestCap()?"loot_chest_full":"loot_chest")||""}<small>${tot}/${a.chestCap()/1e3}k</s')

# ---- performance (no gameplay change)
rep('var growthBonus=(u,s)=>{', 'var growthBonus=(u,s)=>{let a=ascMul(u),c=u.__gb;return(!c||c.cls!==u.cls||c.lv!==u.level||c.a!==a)&&(c=u.__gb={cls:u.cls,lv:u.level,a}),c[s]??(c[s]=__gb0(u,s))},__gb0=(u,s)=>{')
rep('fl(key,args,flags=""){this.log(F(key,...args),flags)}', 'fl(key,args,flags=""){this.logging&&this.log(F(key,...args),flags)}')
rep('barLoop=t=>{if(!barsShown()){barOn=!1;return}try{liveBars()}catch{}requestAnimationFrame(barLoop)}', 'barLoop=t=>{if(!barsShown()){barOn=!1;return}if(t-lastBar>=50){lastBar=t;try{liveBars()}catch{}}requestAnimationFrame(barLoop)}')
rep('for(let[key,o]of Object.entries(C2DECO)){try{let im=await load(o.base||key);if(!im)continue;', 'await Promise.all(Object.entries(C2DECO).map(async([key,o])=>{try{let im=await load(o.base||key);if(!im)return;')
rep('if(url)globalThis.__DECO[key]=url}catch(e){}}}function fromPack(', 'if(url)globalThis.__DECO[key]=url}catch(e){}}))}function fromPack(')
rep('matching(key){return[...this.all(),...Object.values(this.hero).map(h=>h.q).filter(Boolean)].filter(q=>q.key===key)}', 'matching(key){let o=[];for(let q of this.kings)q.key===key&&o.push(q);for(let d of DOCTRINES)for(let q of this.lists[d]??[])q.key===key&&o.push(q);for(let h of Object.values(this.hero))h.q&&h.q.key===key&&o.push(h.q);return o}')
rep('function c2Affix(id){if(!C2_DUN[id])return null;let day=new Date().toDateString();', 'var __DS={t:-1,s:""};function c2Affix(id){if(!C2_DUN[id])return null;let now=Date.now();now-__DS.t>=1e3&&(__DS={t:now,s:new Date(now).toDateString()});let day=__DS.s;')

import hashlib

# ---- Bulk sell + phone-sized dialogs on desktop
rep('tiles=ids.map(id=>{let it=D.items[id];return`<button class="itile" data-open="item" data-id="${id}">${sprite(it.image,it.name)}<i>${g.items[id]}</i></button>`}).join("");return{title:S2("headquarters_storage_name"),body:`<div class="fgrid">',
 'SELON=!!ui.stSelOn,SEL=ui.stSel??{},tiles=ids.map(id=>{let it=D.items[id];return SELON?`<button class="itile ${SEL[id]?"picked":""} ${it.notSellable?"dis":""}" data-act="stPick" data-id="${id}">${sprite(it.image,it.name)}<i>${g.items[id]}</i></button>`:`<button class="itile" data-open="item" data-id="${id}">${sprite(it.image,it.name)}<i>${g.items[id]}</i></button>`}).join(""),SC=Object.keys(SEL).filter(i=>SEL[i]&&(g.items[i]??0)>0).length;return{title:S2("headquarters_storage_name"),foot:SELON?`<button class="tx" data-act="stAll">ALL</button><button class="tx orange" data-act="stSell" ${SC?"":"disabled"}>SELL (${SC})</button>`:"",body:`<button class="mini stmode ${SELON?"on":""}" data-act="stMode">${SELON?"Cancel selection":"Select to sell"}</button><div class="fgrid">')
rep('case"stToggle":', 'case"stMode":ui.stSelOn=!ui.stSelOn,ui.stSel={},render();break;case"stPick":{ui.stSel??={};let _it=D.items[id];_it&&!_it.notSellable&&(ui.stSel[id]?delete ui.stSel[id]:ui.stSel[id]=1),render();break}case"stAll":{ui.stSel={};for(let i of Object.keys(g.items))(g.items[i]??0)>0&&D.items[i]&&!D.items[i].notSellable&&((ui.stVis??"all")==="all"||({weapons:["weapon"],armors:["armor"],accessories:["accessory"],consumables:["food","potion","consumable","egg","upgrade"],materials:["material"]})[ui.stVis].includes(D.items[i].type))&&(ui.stSel[i]=1);render();break}case"stSell":{let L=Object.keys(ui.stSel??{}).filter(i=>(g.items[i]??0)>0),free=cap.market(g)-g.market.length-g.sold.length,pick=L.slice(0,Math.max(0,free));if(!pick.length){toast("Market is full.",!0);break}let tot=pick.reduce((s,i)=>s+sellPrice(D.items[i])*g.items[i],0);ask(`Sell ${pick.length} item type(s) (all copies, about ${fmt(tot)} gold)?${L.length>pick.length?" Only "+pick.length+" fit the market queue; the rest stay selected.":""}`,()=>{let n=0;for(let i of pick)g.sell(i,Math.min(g.items[i],99999)).ok&&(n++,delete ui.stSel[i]);toast(`Listed ${n} item type(s).`),render()},"SELL");break}case"stToggle":')
rep('<style>.dlg.d-storage .glist .igrid,', '<style>.d-hero .desc{font-size:var(--fs-sm)}.ascinfo{font-size:.8rem;line-height:1.35;margin:0 0 8px}.dlg.d-storage .stmode{margin:0 0 10px}.dlg .itile.picked{outline:3px solid #f5a623;outline-offset:-3px;filter:brightness(1.25)}.dlg .itile.dis{opacity:.35}@media (min-width:1000px){.modal .dlg:not(.drawerdlg){width:min(420px,100%);max-height:min(860px,calc(100dvh - 24px))}}.dlg.d-storage .glist .igrid,')

# ---- Bestiary: unlocked recipes under a tapped loot item
rep('<div class="desc">${esc(String(tip)).replace(/\\n/g,"<br>")}</div>`}function gearHelp', '<div class="desc">${esc(String(tip)).replace(/\\n/g,"<br>")}</div>${ui.eh?.startsWith?.("loot:")?__lootRec(ui.eh.slice(5)):""}`}function gearHelp')

# ---- Ascension + Loyalty Point details live in the Doctrine window
rep('<p class="dim">${pts} Loyalty Points available</p>', '${__ascInfo(a,pts)}')
rep('return{title:"Doctrine",body:`<div class="row"><select id="doc-${a.id}">', 'return{title:"Doctrine",body:`${__ascInfo(a)}<div class="row"><select id="doc-${a.id}">')

# ---- Raids never spawn Blight (tainted) variants
rep('return c2xRS(this,x.map(c2Mk))}', 'return c2xRS(this,x.map(this.def.kind==="raid"?makeEnemy:c2Mk))}')
import glob
DH = os.path.basename([f for f in glob.glob(os.path.join(D,'..','data-*.json'))][0])[5:13]
rep('data-8ac66a83.json', 'data-'+DH+'.json', 2)
open(os.path.join(D,'..','index.html'), 'w', encoding='utf-8').write(s)
print('ok', len(s))
