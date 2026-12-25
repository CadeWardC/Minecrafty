#!/bin/bash
# plays the addon with simulated players on the real Bedrock server; usage: bedrock.sh [ffa many]
cd "$(dirname "$0")/.."; R=../BedWars_Addon; i=0; B=./bedrock_server.exe; [ "$(uname)" = Linux ] && { B=./bedrock_server; export LD_LIBRARY_PATH=.; }
for s in ${@:-ffa late many again}; do i=$((i+1)); d=bedrock_$s; [ -d $d ] || cp -r bedrock $d; rm -rf $d/worlds $d/behavior_packs/BedWars_BP $d/resource_packs/BedWars_RP; cp -r bedrock/worlds $d/worlds; rm -rf "$d/worlds/Bedrock level/db"; cp -r $R/BedWars_BP $d/behavior_packs/; cp -r $R/BedWars_RP $d/resource_packs/
sed "s/SCN()/$s()/;s/SCN/$s/g" harness/bedrock_test.js >> $d/behavior_packs/BedWars_BP/scripts/main.js
sed -i "s/^server-port=.*/server-port=$((19560+i*2))/;s/^server-portv6=.*/server-portv6=$((19561+i*2))/;s/^max-players=.*/max-players=60/" $d/server.properties
python - $d <<'P'
import sys,struct,json
d=sys.argv[1]; f=d+'/worlds/Bedrock level/level.dat'; b=bytearray(open(f,'rb').read())
for k in (b'experiments_ever_used',b'saved_with_toggled_experiments'): b[b.find(k)+len(k)]=1
i=b.find(b'\n\x0b\x00experiments')+14; b[i:i]=b'\x01\x08\x00gametest\x01'; b[4:8]=struct.pack('<i',len(b)-8); open(f,'wb').write(b)
m=d+'/behavior_packs/BedWars_BP/manifest.json'; j=json.load(open(m)); j['dependencies'].append(dict(module_name='@minecraft/server-gametest',version='1.0.0-beta')); json.dump(j,open(m,'w'))
for k in ('behavior','resource'):
  h=json.load(open(f'{d}/{k}_packs/BedWars_{k[0].upper()}P/manifest.json'))['header']; json.dump([dict(pack_id=h['uuid'],version=h['version'])],open(f'{d}/worlds/Bedrock level/world_{k}_packs.json','w'))
q=d+'/behavior_packs/BedWars_BP/scripts/main.js'; t=open(q,encoding='utf8').read(); o='catch { return fallback; } };'; assert t.count(o)==1
t=t.replace(o,'catch (e) { const k = String(e) + " " + f; if (!__sw.has(k)) { __sw.add(k); console.warn("T    swallowed " + String(e) + " <- " + String(f).slice(0, 140)); } return fallback; } }; const __sw = new Set();'); open(q,'w',encoding='utf8').write(t)
P
(cd $d; { for k in $(seq ${CAP:-160}); do sleep 1; grep -qE "T $s (PASS|[0-9]+ FAILED)" out.txt 2>/dev/null && break; done; echo stop; sleep 2; } | timeout $((${CAP:-160}+20)) $B > out.txt 2>&1) & done; wait
for s in ${@:-ffa late many again}; do grep -aE "Scripting|ERROR|WARN|T " bedrock_$s/out.txt | grep -avE "ALLOW|TELEM|====|Allow list" | sed -E 's/^\[[^]]*\] *(\[Scripting\])? *//' | cut -c1-500 | head -120; done
