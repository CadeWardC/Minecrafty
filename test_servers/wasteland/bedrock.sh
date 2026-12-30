#!/bin/bash
# rebuilds the addon and plays it with a simulated player on the real Bedrock server. usage: bash test_servers/wasteland/bedrock.sh [base guns mobs moves defense bike buggy muscle truck van armored heli heli_b chopper chopper_b plane plane_b cargo cargo_b skills skills2 night world]
cd "$(dirname "$0")"; R=../../Wasteland_Addon
# only when something in tools/wasteland changed since the last time
if [ -n "$(find ../../tools/wasteland -type f \( -name '*.py' -o -name '*.js' -o -name '*.json' \) -newer $R/Wasteland_BP/manifest.json | head -1)" ]; then python ../../tools/wasteland/build_bedrock.py || exit 2; fi
 i=0
for s in ${@:-base guns}; do D=run_bedrock_$s$SFX; i=$((i+1))
# Windows asks about its firewall once for every folder a server runs in, so new ones are only made with NEW=1
if [ ! -d $D ] && [ -z "$NEW" ] && [ "$(uname)" != Linux ]; then echo "no folder $D. Use an existing one, or NEW=1 (brings up a firewall question)"; exit 3; fi
if [ ! -d $D ]; then cp -r ../bedrock $D; rm -rf $D/behavior_packs/BedWars_BP $D/resource_packs/BedWars_RP; fi
rm -rf $D/worlds $D/behavior_packs/Wasteland_BP $D/resource_packs/Wasteland_RP $D/out.txt; cp -r ../bedrock/worlds $D/worlds; rm -rf "$D/worlds/Bedrock level/db"; cp -r $R/Wasteland_BP $D/behavior_packs/; cp -r $R/Wasteland_RP $D/resource_packs/
[ $s = oil ] && { mkdir -p old; [ -s old/old_rig.mcstructure ] || git show a192a13:Wasteland_Addon/Wasteland_BP/structures/wl/oil_rig.mcstructure > old/old_rig.mcstructure; cp old/old_rig.mcstructure $D/behavior_packs/Wasteland_BP/structures/wl/; }      # a rig from before there were pumps
[ ${s%2} = world -o $s = worldlag ] || rm -rf $D/behavior_packs/Wasteland_BP/{biomes,feature_rules,worldgen}
sed -i "s/^server-port=.*/server-port=$((${PORT:-19588}+i*2))/;s/^server-portv6=.*/server-portv6=$((${PORT:-19588}+1+i*2))/" $D/server.properties
python - $D $s <<'P'
import sys,struct,json; sys.path.insert(0,'../../tools/wasteland'); from data import *
d=sys.argv[1]; f=d+'/worlds/Bedrock level/level.dat'; b=bytearray(open(f,'rb').read())
for k in (b'experiments_ever_used',b'saved_with_toggled_experiments'): b[b.find(k)+len(k)]=1
if sys.argv[2]=='world2': q=b.find(b'RandomSeed')+10; b[q:q+8]=struct.pack('<q',4242)
if not sys.argv[2].startswith('world'): q=b.find(b'Generator')+9; b[q:q+4]=struct.pack('<i',2)      # flat land, so no mountain stands where something is tested
i=b.find(b'\n\x0b\x00experiments')+14; b[i:i]=b'\x01\x08\x00gametest\x01'; b[4:8]=struct.pack('<i',len(b)-8); open(f,'wb').write(b)
B=d+'/behavior_packs/Wasteland_BP/'; j=json.load(open(B+'manifest.json')); j['dependencies'].append(dict(module_name='@minecraft/server-gametest',version='1.0.0-beta')); json.dump(j,open(B+'manifest.json','w'))
for n,p in (('behavior',B),('resource',d+'/resource_packs/Wasteland_RP/')): h=json.load(open(p+'manifest.json'))['header']; json.dump([dict(pack_id=h['uuid'],version=h['version'])],open(d+f'/worlds/Bedrock level/world_{n}_packs.json','w'))
sub=lambda k:{'planks':'oak_planks'}.get(k,k); T=[]
for r,n,s,i in CRAFT.values():
    if s: g=[sub(i[c]) if c!=' ' else '-' for row in s for c in row]; w,h=len(s[0]),len(s)
    else: g=[sub(x) for x in i]; w,h=3,(len(g)+2)//3
    T.append([r,n,w,h,g])
c=dict(table=T,smelt=[[a,b[0],"smoker" if a in FOOD else "blast_furnace"] for a,b in SMELT.items()],names={k:name(k) for k in [*ITEMS,*VANILLA,*GUNS,*DEVICES,*CARS,*BENCHES]},letters={**LETTERS},shapes=[[r.replace(' ','-') for r in q.shape] for t,_,_,q in RECIPES if TABS[t][0] in GRIDS])
if sys.argv[2]=='bench':
    import glob
    for f in glob.glob(B+'recipes/bench_*.json'): t=open(f).read(); open(f,'w').write(t.replace('"wl_workbench"','"wl_workbench", "crafting_table"'))      # crafters only know this one
open(B+'scripts/test.js','w',encoding='utf8').write((open('bedrock_test.js',encoding='utf8').read()+open('bedrock_test2.js',encoding='utf8').read()).replace('__CASES__',json.dumps(c)).replace('__SCN__',sys.argv[2])); open(B+'scripts/main.js','a').write('\nimport "./test.js";\n')
if sys.argv[2] in ('lag','worldlag'): m=open(B+'scripts/main.js',encoding='utf8').read(); open(B+'scripts/main.js','w',encoding='utf8').write('import "./lag_meter.js";\n'+m); open(B+'scripts/lag_meter.js','w').write(open('lag_meter.js').read())
P
(cd $D; { for k in $(seq $((${LIMIT:-125}-20))); do sleep 1; grep -q "T RESULT" out.txt 2>/dev/null && break; done; echo stop; sleep 2; } | LD_LIBRARY_PATH=. timeout ${LIMIT:-125} ./bedrock_server$([ "$(uname)" = Linux ] || echo .exe) > out.txt 2>&1) & done; wait
for q in world world2; do [ -n "$(echo " ${*} " | grep " $q ")" ] && grep -qa "T MAP" run_bedrock_$q/out.txt && python - $q <<'P'
import re,json,sys; sys.path.insert(0,'../../tools/wasteland'); from PIL import Image; import world as W
t=open(f'run_bedrock_{sys.argv[1]}/out.txt',encoding='utf8',errors='replace').read(); rows=re.findall(r'T MAP (.*)',t); key={v:k for k,v in json.loads(re.search(r'T KEY (.*)',t)[1]).items()}
C={**W.COLORS,'sand':(219,207,163),'grass_block':(110,130,60),'tuff':(108,109,102),'stone':(125,125,125),'deadbush':(150,110,50),'oak_log':(110,85,50),'brick_block':(150,97,83),'hardened_clay':(152,94,67)}
im=Image.new('RGB',(len(rows[0]),len(rows))); [im.putpixel((x,z),C.get(key.get(c,'?'),(255,0,255) if c=='?' else (150,140,130))) for z,r in enumerate(rows) for x,c in enumerate(r) if x<im.width]; im.resize((im.width*4,im.height*4),0).save(f'run_bedrock_{sys.argv[1]}/map.png')
P
done
for s in ${@:-base guns}; do D=run_bedrock_$s$SFX; echo "##### Bedrock $s"; grep -aE "Scripting|ERROR|WARN|T " $D/out.txt | grep -avE "T MAP|T KEY|ALLOW|TELEM|====|Allow list" | sed -E 's/^\[[^]]*\] *(\[Scripting\])? *//' | cut -c1-600; done
