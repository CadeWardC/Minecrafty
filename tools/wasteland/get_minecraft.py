"""Gets the Minecraft versions build_java.py reads, straight from Mojang. Only needed where the launcher hasn't installed them.
python get_minecraft.py          downloads what is missing
python get_minecraft.py --check  only compares what is there with Mojang's list"""
import hashlib, json, os, sys, urllib.request
from versions import VERSIONS
LIST = "https://piston-meta.mojang.com/mc/game/version_manifest_v2.json"
get = lambda url: urllib.request.urlopen(url, timeout=60).read()
sha = lambda b: hashlib.sha1(b).hexdigest()
known = {v["id"]: v["url"] for v in json.loads(get(LIST))["versions"]}
for ver in ("26.2", "26.4.1"):
    want = json.loads(get(known[ver]))["downloads"]["client"]; path = os.path.join(VERSIONS, ver, ver + ".jar")
    if os.path.exists(path) and sha(open(path, "rb").read()) == want["sha1"]: print(ver, "is there and matches Mojang's"); continue
    if "--check" in sys.argv: print(ver, "is missing or different:", path); continue
    if os.path.exists(path): sys.exit(f"{path} is not Mojang's original, so it was left alone")
    data = get(want["url"])
    if sha(data) != want["sha1"]: sys.exit(f"{ver} arrived damaged, try again")
    os.makedirs(os.path.dirname(path), exist_ok=True); open(path, "wb").write(data); print(ver, "downloaded")
