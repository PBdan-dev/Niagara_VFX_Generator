import json, sys
# Met en forme la sortie JSON de audit_briques_0412.py (fichier passe en argument).
raw = json.loads(open(sys.argv[1], encoding='utf-8').read())
rv = raw['returnValue'] if isinstance(raw, dict) else raw
if isinstance(rv, str):
    rv = json.loads(rv)
o = json.loads(rv['o'])
for sysn, d in o.items():
    print('=====', sysn)
    if isinstance(d, str):
        print(d); continue
    print('  user:', ', '.join(d['user']))
    for e, v in d['em'].items():
        print('  --', e, 'on' if v['on'] else 'OFF', v['sim'])
        for k, m in v['mods'].items():
            if m: print('     ', k, ':', ', '.join(m))
        for r in v['r']:
            print('      R', r.get('cls'), {k: x[:110] for k, x in r.get('p', {}).items() if 'Material' in k or 'Mesh' in k and 'Mode' not in k})
