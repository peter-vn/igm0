#!/usr/bin/env python3
"""Data of IGM Infinity = Circle 2 data + the web 1.2.49-1.3.4 data fixes (1.2.48 -> 1.3.4 delta).
Scarlet/strand texts keep the Circle 2 version. Writes ../data-<sha8>.json (delete the old one first)."""
import json, copy, os, hashlib
D = os.path.dirname(os.path.abspath(__file__))
L = lambda n: json.load(open(os.path.join(D, n)))
e, b, c = L('data-web-1.2.48.json'), L('data-web-1.3.4.json'), L('data-circle2-c2-0.29.json')
key = lambda x: x.get('id', x.get('key', x.get('result')))
out = copy.deepcopy(c)
for k in b:
    if isinstance(b[k], list):
        E = {key(x): x for x in e[k]}; B = {key(x): x for x in b[k]}; C = {key(x): x for x in out[k]}
        for i, x in B.items():
            if i not in E:
                if i not in C: out[k].append(x)
            elif E[i] != x and i in C:
                for f in set(E[i]) | set(x):
                    if E[i].get(f) != x.get(f):
                        if f in x: C[i][f] = x[f]
                        else: C[i].pop(f, None)
    elif isinstance(b[k], dict):
        for f in set(e[k]) | set(b[k]):
            if e[k].get(f) != b[k].get(f): out[k][f] = b[k][f]
ci = {x['id']: x for x in c['items']}; oi = {x['id']: x for x in out['items']}
for i in ['CrimsonStrand', 'EmberStrand']: oi[i]['name'], oi[i]['desc'] = ci[i]['name'], ci[i]['desc']
for s in ['armor_light_scarlet_regalia_effect', 'armor_heavy_scarlet_citadel_effect']: out['strings'][s] = c['strings'][s]
raw = json.dumps(out, separators=(',', ':')).encode()
name = 'data-' + hashlib.sha256(raw).hexdigest()[:8] + '.json'
open(os.path.join(D, '..', name), 'wb').write(raw); print(name)
