#!/usr/bin/env python3
"""Build IGM Infinity index.html from the original port (orig.html) by exact, asserted replacements."""
import re, sys, os
D = os.path.dirname(os.path.abspath(__file__))
s = open(os.path.join(D,'base-web-1.3.4.html'), encoding='utf-8').read()
mod = open(os.path.join(D,'infinity_module.js'), encoding='utf-8').read()

def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count:
        sys.exit(f'pattern count {n} != {count}: {old[:90]!r}')
    s = s.replace(old, new)

# ---- identity
rep('<title>Idle Guild Master', '<title>IGM Infinity')
rep('content="Guild Master">', 'content="IGM Infinity">')
rep('var SAVE_KEY="igm_web_save_v1";', 'var SAVE_KEY="igm_infinity_save_v1";' + mod)
rep('g.storage.removeItem("igm_web_save_v1")', 'g.storage.removeItem(SAVE_KEY)')
rep('var WEB_VERSION="1.3.4 (2026-11-23)"', 'var WEB_VERSION="Infinity 0.1 (2026-11-30, based on web 1.3.4)"')
rep('${[sec("What\'s new in 1.3.4",[',
    '${[sec("IGM Infinity",["Endless dungeons: after a dungeon reaches room 250, every further 250 rooms opens the next depth. Monster HP and damage +15% per depth; experience x(2 - 0.9^(depth-1)), at most x2. A wipe returns to the last checkpoint (depth 1, 5, 10, ...). Pick the depth and switch Deeper ON/OFF in the team screen.","Abyss Stones: from depth 2 monsters may drop them (1% per depth above 1, at most 25%); finishing depth d gives d stones.","Raid items in deep dungeons: from depth 10 each monster has a 0.05% chance to drop an item of the raids that dungeon unlocks.","Infinity Tower: appears when 3 dungeons are cleared (room 250). 25 rooms per floor; each floor draws its rooms from a random cleared dungeon, scaled up to your hardest cleared dungeon, then +15% per floor (every 10th floor +50% more). Checkpoint every 5 floors. Rewards: experience of the hardest cleared dungeon (up to x2), 1 + floor/5 Abyss Stones per floor, from floor 10 a 20% chance per floor of a raid item, 50 gems the first time each 10th floor is cleared.","Raid item upgrade: open a raid weapon, armor or accessory in storage. +1 costs that spare copy and 10 x (next level) Abyss Stones; each + gives +5% to the item stats for every copy you own.","Endless Ascension replaces Paragon: a level 45 final-class hero can always ascend again. Ascension K: every level above the previous class maximum gives +(1 + 0.5 x K) to the main stat (sword Con, staff Int, bow and dagger Dex); the bonus is kept forever. Experience per level is the same as before ascending (no x1.5). Old Paragon ranks become Ascension counts; their stat multipliers are removed.","Saves are separate from Idle Guild Master (key igm_infinity_save_v1). Move a save with Export / Import."]),sec("What\'s new in 1.3.4",[')

# ---- data
rep('D.vec=raw.vectors??{},D}', 'D.vec=raw.vectors??{},__infData(D),D}')

# ---- experience and ascension
rep('ASC_EXP=1.5', 'ASC_EXP=1')
rep('u.exp>=need&&(u.level++,u.exp=0,u.hp=maxHp(u))',
    'u.exp>=need&&(u.level++,u.cyc&&u.level>__pmax(u.cls)&&(u.flat=(u.flat||0)+1+.5*u.cyc),u.exp=0,u.hp=maxHp(u))')
rep(';let eq=esum(u,EQ_KEY[s]);', ';u.flat&&s===__main(u)&&(base+=Math.floor(u.flat));let eq=esum(u,EQ_KEY[s]);')
rep('canAscend(a){return!!a&&a.def.maxLevel>=45&&a.level>=a.def.maxLevel&&(!a.ascended||(a.paragon??0)<PARAGON.max)}',
    'canAscend(a){return!!a&&a.def.maxLevel>=45&&a.level>=a.def.maxLevel}')
rep('a.ascended=!0,paragon&&(a.paragon=(a.paragon??0)+1)', 'a.cyc=paragon?(a.cyc||1)+1:1,a.ascended=!0')
rep('a.ascended?(a.paragon??0)>=PARAGON.max?fail(`Paragon ${PARAGON.max} is the highest rank.`):(a.paragon=(a.paragon??0)+1,',
    'a.ascended?(a.cyc=(a.cyc||1)+1,')
rep('(a.ascended=!0,a.hp=maxHp(a),this.removeItem("Intercession",1)', '(a.ascended=!0,a.cyc=1,a.hp=maxHp(a),this.removeItem("Intercession",1)')
rep('paragon:a.paragon??0,traitRarePlus:!!a.traitRarePlus}', 'paragon:0,cyc:a.cyc??0,flat:a.flat??0,traitRarePlus:!!a.traitRarePlus}')
rep('let mk=o=>makeAdv(o.cls,o);', 'let mk=o=>Object.assign(makeAdv(o.cls,o),{cyc:o.cyc??(o.ascended?1+(o.paragon??0):0),flat:o.flat??0,paragon:0});')
rep('for(let a of this.advs)(a.paragon??0)>PARAGON.max&&(a.paragon=PARAGON.max);', '')
# UI texts for ascension
rep('${a.paragon?`<span class="pg">P${a.paragon}</span>`:""}', '${(a.cyc??0)>1?`<span class="pg">A${a.cyc}</span>`:""}')
rep('${a.paragon?` ${hhb("paragon","orange",`Paragon ${a.paragon}`)}`:""}',
    '${a.cyc?` <span class="orange">Ascension ${a.cyc} (+${Math.floor(a.flat||0)} ${__main(a).toUpperCase()}, next levels +${1+.5*a.cyc})</span>`:""}')
rep('if(id==="Intercession"&&a.ascended&&(a.paragon??0)>=PARAGON.max)return"";', '')
rep('a.ascended?`P${a.paragon??0}`:`L${a.level}`', 'a.ascended?`A${a.cyc||1}`:`L${a.level}`')
rep('${ad.nick} gains Paragon ${(ad.paragon??0)+1} without resetting the level?', '${ad.nick} gains Ascension ${(ad.cyc||1)+1} without resetting the level?')
rep('${ad?.nick??""} gains Paragon ${(ad?.paragon??0)+1} without resetting the level?', '${ad?.nick??""} gains Ascension ${(ad?.cyc||1)+1} without resetting the level?')
rep('"Paragon rank gained."', '"Ascension gained."', 2)
m = re.search(r'let msg=ad\.ascended\?`Reach Paragon.*?\(max rank \$\{PARAGON\.max\}\)\.`:', s, re.S)
assert m, 'ascend msg'
s = s[:m.start()] + ('let msg=ad.ascended?`Ascend ${ad.nick} again (Ascension ${(ad.cyc||1)+1})?\n\nThey will revert to a ${D.advs[g.ascendTarget(ad)].name} at level 1 '
    '(gear, traits, potions, doctrine and the +${Math.floor(ad.flat||0)} bonus stats are kept). From now on every level above the previous class maximum gives +${1+.5*((ad.cyc||1)+1)} ${__main(ad).toUpperCase()}.`:') + s[m.end():]

# ---- equipment upgrades
rep('esum=(u,k)=>equip(u).reduce((s,e)=>s+(typeof e.stats?.[k]=="number"?e.stats[k]:0),0)',
    'esum=(u,k)=>equip(u).reduce((s,e)=>s+(typeof e.stats?.[k]=="number"?e.stats[k]*(e.stats[k]>0&&UPG[e.id]?1+INF.upgPct*UPG[e.id]:1):0),0)')
rep('dungeonOrder(){return[',
    'upgradeItem(id){if(!D.items[id]||!D.infUpg?.has(id))return fail("Only raid weapons, armor and accessories can be upgraded.");let n=this.upg[id]??0,cost=INF.upgCost*(n+1);if(!((this.items[id]??0)>=1))return fail("You need a spare copy of this item in storage.");if((this.items.AbyssStone??0)<cost)return fail(`You need ${cost} Abyss Stones.`);this.removeItem(id,1),this.removeItem("AbyssStone",cost),this.upg[id]=n+1;for(let a of this.advs)a.hp=Math.min(a.hp,maxHp(a));return ok()},dungeonOrder(){return[')
rep('</div></div>\n    <p class="idesc"><i>${esc(it.desc||D.strings[it.descKey]||"")}</i></p>',
    '</div></div>\n    <p class="idesc"><i>${esc(it.desc||D.strings[it.descKey]||"")}</i></p>${__upgHtml(id,o)}')

# ---- game state
rep('this.areas={};for(let def of Object.values(D.areas)){let a=new Area(def,this.world());a.unlocked=def.id==="EnchantedForest",a.tries=!0,this.areas[def.id]=a}',
    'this.upg={},this.storage&&(UPG=this.upg),this.areas={};for(let def of Object.values(D.areas)){let a=new Area(def,this.world());a.G=this,a.unlocked=def.id==="EnchantedForest",a.tries=!0,this.areas[def.id]=a}')
rep('drops:a.drops};return{version:1,', 'drops:a.drops,depth:a.depth??1,maxDepth:a.maxDepth??1,deep:a.deep!==!1,lap:a.lap??0,srcId:a.srcId??null,gemFloor:a.gemFloor??0};return{version:1,upg:this.upg??{},')
rep('petId:st.petId??null,drops:st.drops})', 'petId:st.petId??null,drops:st.drops,depth:st.depth??1,maxDepth:st.maxDepth??1,deep:st.deep!==!1,lap:st.lap??0,srcId:st.srcId??null,gemFloor:st.gemFloor??0})')
rep('this.reset();let mk=', 'this.reset(),this.upg=s.upg??{},this.storage&&(UPG=this.upg);let mk=')

# ---- area engine
rep('this.ps=null,this.script=SCRIPTS[def.id]??null}', 'this.ps=null,this.script=SCRIPTS[def.id]??null,this.depth=1,this.maxDepth=1,this.deep=!0,this.lap=0,this.srcId=null,this.gemFloor=0}')
rep('tick(){if(this.exploringIds.length){', 'tick(){__setScale(this);try{return this.__tick()}finally{__MF=1,__EF=1}}__tick(){if(this.exploringIds.length){')
rep('function makeEnemy(cls){let def=D.enemies[cls];if(!def)throw new Error("No enemies "+cls);', 'function makeEnemy(cls){let def=D.enemies[cls];if(!def)throw new Error("No enemies "+cls);def=__scaleDef(def);')
rep('rollEnemies(){let r=rnd3()*1e3', 'rollEnemies(){if(this.id==="InfinityTower")return __towerRoll(this);let r=rnd3()*1e3')
rep('incrementProgress(){if(this.quest("longMarch",1),', 'incrementProgress(){if(this.id==="InfinityTower")return __towerStep(this);if(this.isDungeon&&this.progress>=MAX_PROGRESS&&__deepStep(this),__towerUnlock(this),this.quest("longMarch",1),')
rep('case ACTION.RESPAWN:this.recap.wipes++,', 'case ACTION.RESPAWN:__onWipe(this),this.recap.wipes++,')
rep('anyDrop||this.log(T("log_no_drops")),this.corpses=[]}', 'anyDrop=__infLoot(this,logDrop)||anyDrop,anyDrop||this.log(T("log_no_drops")),this.corpses=[]}')

# ---- area UI
rep('${bar("act",areaPct(a))}', '${__depthLine(a)}${bar("act",areaPct(a))}')
rep('<b class="dn">${esc(a.def.name)}</b>', '<b class="dn">${esc(a.def.name)}${a.id==="InfinityTower"?` · F${a.depth||1}`:(a.depth||1)>1?` · D${a.depth}`:""}</b>')
rep('<div class="team">${slots}</div>${petBtn}', '<div class="team">${slots}</div>${petBtn}${__depthPick(a)}')
rep('var EXPEDITION_ACTIONS={', 'var EXPEDITION_ACTIONS={infDepth:(b,id,g)=>{let a=g.areas[id];if(!a||a.exploringIds.length)return;let st=__depthSteps(a),i=Math.max(0,st.indexOf(a.depth||1));i=Math.max(0,Math.min(st.length-1,i+Number(b.dataset.d))),a.depth=st[i],a.lap=0,a.id==="InfinityTower"&&(a.progress=0,__pickSrc(a)),render()},infDeep:(b,id,g)=>{let a=g.areas[id];a&&(a.deep=a.deep===!1,render())},upgItem:(b,id,g)=>{res(g.upgradeItem(id),"Item upgraded."),render()},')

open(os.path.join(D,'..','index.html'), 'w', encoding='utf-8').write(s)
print('ok', len(s))
