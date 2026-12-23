#!/bin/bash
# rebuilds the Java packs and plays them on real servers. usage: bash test_servers/wasteland/java.sh [base guns mobs defense bike buggy muscle truck van armored heli chopper plane cargo skills skillcar camera world], two at a time is comfortable   (V="26.2" for one version)
cd "$(dirname "$0")"; export PATH="$PATH:/c/Program Files/Java/jdk-25/bin"; W="$(cygpath -m "$PWD")"; J="$(cygpath -m "$PWD/../java")"; R=../..; python cases.py || exit 2
VS="${V:-26.2 26.4.1}"; i=0
for v in $VS; do if [ $v = 26.2 ]; then CP="$(find "$J/libraries" "$J/versions" -name '*.jar' | tr '\n' ';')"; else CP="$(cat ../harness/cp264.txt);"; fi
c=classes_$v; mkdir -p $c; javac -nowarn -d $c -cp "$CP" PlayW.java > $c.txt 2>&1 || { cat $c.txt; exit 2; }
for s in ${@:-base guns}; do i=$((i+1)); d=run_${v}_$s; rm -rf "$d"; mkdir -p $d/world/datapacks; cp -r $R/Wasteland_Datapack $d/world/datapacks/; [ -n "$PLAIN" ] && rm -rf $d/world/datapacks/*; [ $s = world -o $s = speed ] || rm -rf $d/world/datapacks/Wasteland_Datapack/data/minecraft/dimension; cp ../java/eula.txt $d/; sed "s/25599/$((25650+i))/;s#^level-type=.*#level-type=minecraft\\\\:$([ $s = world -o $s = speed ] && echo normal || echo flat)#;s#^level-seed=.*#level-seed=${SEED:-7}#" ../java/server.properties > $d/server.properties
(cd $d; timeout 120 java -Xmx1200m -Dscn=$s $(case $s in bike|buggy|muscle|truck|van|armored|heli|chopper|plane|cargo|skillcar|skills|camera) echo -Drate=100;; esac) --add-opens java.base/java.lang=ALL-UNNAMED -cp "$CP;$W/$c" PlayW < /dev/null > out.txt 2>&1) & done; done; wait
for v in $VS; do for s in ${@:-base guns}; do echo "##### Java $v $s"; o=run_${v}_$s/out.txt; sed -n '/=== START/,$p' $o | sed -E 's/^\[[^]]*\] \[[^]]*\]: (\[STDOUT\]: )?//' | grep -aE "^  (ok|FAIL|--) |RESULT|Exception|Caused|at PlayW" | cut -c1-420
echo "pack errors:"; grep -aE "/ERROR|Couldn't|Failed to (load|parse)|wl:" $o | grep -v "No key layers\|system info\|STDOUT\|Perflib" | cut -c1-700 | head -20; done; done
