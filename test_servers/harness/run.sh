#!/bin/bash
# real-server playthrough of the datapack; usage: run.sh [ffa teams big solo]
cd "$(dirname "$0")"; W="$PWD"; R="$PWD/../.."; P=:
if [ "$(uname)" = Linux ]; then for q in /usr/lib/jvm/java-25*/bin; do export PATH="$q:$PATH"; done; VV="${V:-26.2}"; [ "$VV" = 26.2 ] || K="_${VV//./}"; mkdir -p c$K; CP="$(find "$W/../java_$VV/libraries" "$W/../java_$VV/versions" -name '*.jar' | tr '\n' :)$W/c$K"; javac -nowarn -d c$K -cp "$CP" Play.java > javac.txt 2>&1 || { cat javac.txt; exit 2; }
else export PATH="$PATH:/c/Program Files/Java/jdk-25/bin"; J="$(cygpath -m "$PWD/../java")"; R="$(cygpath -m "$PWD/../..")"; W="$(cygpath -m "$PWD")"
CP="$(find "$J/libraries" "$J/versions" -name '*.jar' | tr '\n' ';')$W"
K=""; if [ "$V" = 26.4.1 ]; then K=_264; mkdir -p c264; CP="$(cat cp264.txt);$W/c264"; javac -nowarn -d c264 -cp "$CP" Play.java > javac.txt 2>&1 || { cat javac.txt; exit 2; }; fi   # V=26.4.1 uses the installed 26.4.1
if [ -z "$K" ] && [ ! Play.class -nt Play.java ]; then javac -nowarn -cp "$CP" Play.java > javac.txt 2>&1 || { cat javac.txt; exit 2; }; fi; fi
i=0; for s in ${@:-ffa teams big solo fire}; do i=$((i+1)); d=run${K}_$s; rm -rf "$d"; mkdir -p $d/world/datapacks; cp -r "$R/BedWars_Datapack" $d/world/datapacks/; { cp ../java/eula.txt $d/ 2>/dev/null || echo eula=true > $d/eula.txt; }; sed "s/25599/$((25600+i${K:++20}))/;s/^server-port=.*/server-port=$((25600+i${K:++20}))/;s/max-players=20/max-players=60/" ../java${VV:+_$VV}/server.properties > $d/server.properties
(cd $d; timeout ${CAP:-100} java -Xmx1500m --add-opens java.base/java.lang=ALL-UNNAMED -Dscn=$s -cp "$CP" Play < /dev/null > out.txt 2>&1; echo "rc $?" >> out.txt) & done; wait
for s in ${@:-ffa teams big solo fire}; do sed -n "/^.*=== $s/,\$p" run${K}_$s/out.txt | grep -aoE "(===|  ok   |  FAIL |  --   |   chat |rc |java\.|Caused|	at Play|[a-z]+ (PASS|[0-9]+ FAILED)).*|.*(ERROR|Exception).*" | grep -v "worldgen\|Perflib" | cut -c1-330 | head -${N:-120}; done
