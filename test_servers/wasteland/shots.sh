#!/bin/bash
# photographs the Java packs in the real client (hidden window, muted, own folder). usage: shots.sh [guns,aim,third,bench], or shots.sh site for the website pictures in site.txt
cd "$(dirname "$0")"; export PATH="$PATH:/c/Program Files/Java/jdk-25/bin"; W="$(cygpath -m "$PWD")"; CP="$(cat ../harness/cp264.txt)"; case "$CP" in *26.4.1.jar*) ;; *) CP="$CP;$(cygpath -m "$APPDATA")/.minecraft/versions/26.4.1/26.4.1.jar";; esac
python ../../tools/wasteland/build_java.py || exit 2; mkdir -p classes_client run_client/saves run_client/resourcepacks natives; javac -nowarn -d classes_client -cp "$CP" Shots.java 2> classes_client.txt || { cat classes_client.txt; exit 2; }
rm -rf run_client/saves/world run_client/resourcepacks/* run_client/screenshots; SRC=guns; [ "$1" = world -o "$1" = site ] && SRC=world; cp -r run_26.4.1_$SRC/world run_client/saves/world; rm -rf run_client/saves/world/playerdata run_client/saves/world/players run_client/saves/world/session.lock run_client/saves/world/datapacks/*; cp -r ../../Wasteland_Datapack run_client/saves/world/datapacks/; cp -r ../../Wasteland_ResourcePack run_client/resourcepacks/; [ $SRC = world ] || rm -rf run_client/saves/world/datapacks/Wasteland_Datapack/data/minecraft/dimension
printf 'pauseOnLostFocus:false\ntutorialStep:none\nonboardAccessibility:false\nguiScale:3\nsoundCategory_master:0.0\nresourcePacks:["vanilla","file/Wasteland_ResourcePack"]\nchatVisibility:2\nfov:0.0\nrenderDistance:'$([ $SRC = world ] && echo 14 || echo 6)'\nenableVsync:false\nmaxFps:60\nfullscreen:false\njoinedFirstServer:true\n' > run_client/options.txt
(cd run_client; timeout 150 java -Xmx2g -Dammo="$(grep $'^arg\tammo_pistol\t' ../cases.txt | cut -f3) 30" -Dscenes="${1:-guns,aim,third,bench}" -Dorg.lwjgl.system.SharedLibraryExtractPath="$W/natives" -cp "$CP;$W/classes_client" Shots --version 26.4.1 --accessToken 0 --username Dev --uuid 00000000000000000000000000000001 --gameDir . --assetsDir "$(cygpath -m "$APPDATA")/.minecraft/assets" --assetIndex 36 --width ${WIDTH:-1280} --height ${HEIGHT:-720} --quickPlaySingleplayer world < /dev/null > out.txt 2>&1)
python - <<"P"
import glob
from PIL import Image,ImageDraw
f=sorted(glob.glob("run_client/screenshots/s*.png")); W=3; w,h=640,360
s=Image.new("RGB",(W*w,max(1,(len(f)+W-1)//W)*h))
for i,p in enumerate(f): im=Image.open(p).convert("RGB").resize((w,h)); ImageDraw.Draw(im).text((8,6),p[-28:-4],fill=(255,255,0)); s.paste(im,(i%W*w,i//W*h))
s.save("run_client/sheet.png")
P
grep -aE "READY|DONE|STUCK|NO SHOT|at Shots|wl[:/]|Wasteland" run_client/out.txt | cut -c1-300 | head -30; ls run_client/screenshots
