"""Makes the zips for servers in docs/download. Run after building a pack: python tools/server_zips.py
Each one unzips right into the server's own folder. They never contain a server.properties, so nobody's settings are lost."""
import io, json, os, zipfile

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); OUT = os.path.join(ROOT, "docs", "download")
RAW = "https://raw.githubusercontent.com/CadeWardC/Minecrafty/main/"
def pack(entries):
    """The same files always give the same zip."""
    b = io.BytesIO()
    with zipfile.ZipFile(b, "w") as z:
        for n, data in sorted(entries.items()):
            i = zipfile.ZipInfo(n, (2026, 1, 1, 0, 0, 0)); i.compress_type = zipfile.ZIP_DEFLATED; i.external_attr = 0o644 << 16; z.writestr(i, data)
    return b.getvalue()
def folder(path, to=""):
    out = {}
    for d, _, fs in os.walk(os.path.join(ROOT, path)):
        for f in fs: p = os.path.join(d, f); out[to + os.path.relpath(p, os.path.join(ROOT, path)).replace(os.sep, "/")] = open(p, "rb").read()
    return out
def save(name, entries, steps):
    entries = {**entries, f"{name}_README.txt": steps.strip().replace("\n", "\r\n") + "\r\n"}
    open(os.path.join(OUT, name + ".zip"), "wb").write(pack(entries)); print(f"{name}.zip: {len(entries)} files")

def bedrock(game, title, versions, play):
    e = {}
    for r, kind in (("BP", "behavior"), ("RP", "resource")):
        src = f"{game}_Addon/{game}_{r}"; e.update(folder(src, f"{kind}_packs/{game}_{r}/")); h = json.loads(e[f"{kind}_packs/{game}_{r}/manifest.json"])["header"]
        open(os.path.join(OUT, f"{game}_{r}.zip"), "wb").write(pack(folder(src, f"{game}_{r}/")))       # one pack by itself, to upload and unzip in a panel like Crafty
        e[f"worlds/Bedrock level/world_{kind}_packs.json"] = json.dumps([{"pack_id": h["uuid"], "version": h["version"]}], indent=2) + "\n"
    save(f"{game}_Bedrock_Server", e, f"""
{title} for Bedrock Dedicated Server {versions}

1. Stop the server. Move the folder "worlds/Bedrock level" away if there is one: this needs a new world.
2. Unzip everything into the server's folder, where server.properties is.
   If level-name in server.properties is not "Bedrock level", rename the folder in "worlds" to match.
3. Set this in server.properties, so every player gets the models and textures:
      texturepack-required=true
4. Start the server. {play}

To update: stop the server and unzip the new version over the old one. Keep your world this time.
A world can hold only the packs listed in it. This list replaces the one you had.
""")
def java(game, title, versions, rp, lines, play):
    save(f"{game}_Java_Server", {f"world/datapacks/{game}_Datapack.zip": pack(folder(f"{game}_Datapack"))}, f"""
{title} for a Java server {versions}

1. Start your server once so it makes its files, then stop it. Move the folder "world" away: this needs a new world.
2. Unzip everything into the server's folder, where server.properties is.
   If level-name in server.properties is not "world", rename the folder "world" to match.
3. Set these in server.properties. Players then get the resource pack by themselves:
      resource-pack={RAW}{rp}
      require-resource-pack=true
{chr(10).join("      " + x for x in lines)}
4. Start the server. {play}

To update: stop the server and unzip the new version over the old one. Keep your world this time.
""".replace("require-resource-pack=true\n\n", "require-resource-pack=true\n"))

# for a single player: the packs by themselves, and the add-on as build_bedrock.py made it. Java servers send Wasteland_ResourcePack.zip to everybody who joins
for n in ("Wasteland_Datapack", "Wasteland_ResourcePack"): open(os.path.join(OUT, n + ".zip"), "wb").write(pack(folder(n)))
open(os.path.join(OUT, "Wasteland.mcaddon"), "wb").write(open(os.path.join(ROOT, "Wasteland_Addon", "Wasteland.mcaddon"), "rb").read())
bedrock("Wasteland", "Wasteland", "1.26.70 or newer", "Everyone starts right away.")
bedrock("BedWars", "Bed Wars", "1.26.70 or newer", "Players type /bw:menu to join. An operator can use /bw:lobby to bring everyone in.")
java("Wasteland", "Wasteland", "26.2 to 26.4.1", "docs/download/Wasteland_ResourcePack.zip", ["# or the server may kick people out of aircraft", "allow-flight=true", "# or only operators can build near the spawn", "spawn-protection=0"], "A gold \"Wasteland\" message in chat means it works.")
java("BedWars", "Bed Wars", "26.2 to 26.4.1", "BedWars_Java_ResourcePack/BedWars_Java_ResourcePack.zip", [], "An operator runs /function bw:lobby to bring everyone in. Later players use /trigger bw.menu set 1")
