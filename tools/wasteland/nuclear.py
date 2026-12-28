"""Titanium, uranium, radiation, the reactor, the city's power station, the radio and its locked bunkers: numbers and pictures for both editions."""
import random
from PIL import Image, ImageDraw

RAD = dict(site=30, leak=16, lasts=900, grace=5, most=40, bad=20, every=2, hurt=(1, 2))      # radius of a ruined reactor and of one that broke, and seconds until that is over. Dose: a second in there is 1 up, outside 1 down. Over `grace` it hurts every 2 seconds, over `bad` twice as much
SUIT = tuple(f"hazard_{s}" for s in ("helmet", "chestplate", "leggings", "boots"))
REACTOR = dict(rod=3600, most=4)                                # a Fuel Rod lasts an hour, four fit in
GRID = dict(needs={"transformer": 2, "motor": 1, "copper_wire": 16}, range=100, view=110)      # what fixes a city power station, and how far its gas pumps and street lights are
RADIO = dict(near=180, far=420, wait=24000, old=72000)          # blocks to the bunker it tells you about. A new one every day, or three days later if nobody opened the last one
BUNKER = dict(ground=14, half=6, seen=40)                       # the piece: height of the ground in it, half its width, and how close somebody has to be for it to be there
FIXED = ("gas_pump", "vault_lock", "grid", "keypad", "oil_pump")            # these belong to a place: nobody takes them home
SOLID = ("vault_lock", "grid", "keypad", "oil_pump")                        # and these don't break
BACK = {"gas_pump": "polished_andesite", "vault_lock": "obsidian", "grid": "yellow_concrete", "keypad": "obsidian", "oil_pump": "polished_blackstone"}      # they turn their back to this block
ORE = {"titanium_ore": dict(name="Titanium Ore", java="deepslate_emerald_ore", drop="raw_titanium", many=(1, 1), base=(78, 78, 84), dots=((214, 224, 236), (150, 170, 196), (244, 248, 252))),
       "uranium_ore": dict(name="Uranium Ore", java="emerald_ore", drop="uranium", many=(1, 2), base=(118, 118, 112), dots=((120, 236, 70), (70, 170, 44), (206, 255, 150)))}      # Java has no blocks of its own: these two look after nothing in this world
VEIN = dict(size=4, count=3, low=-60, high=0)

def textures():
    out = {}
    for k, d in ORE.items():
        r = random.Random(k); im = Image.new("RGBA", (16, 16)); px = im.load()
        for x in range(16):
            for y in range(16): v = r.randint(-9, 9) - (8 if (y + (x // 5)) % 5 == 0 else 0); px[x, y] = tuple(max(0, min(255, q + v)) for q in d["base"]) + (255,)
        for x, y in ((3, 3), (10, 2), (6, 7), (12, 8), (2, 11), (8, 12), (13, 13)):
            for a, b in ((0, 0), (1, 0), (0, 1), (1, 1), (-1, 1)):
                if 0 <= x + a < 16 and 0 <= y + b < 16: px[x + a, y + b] = d["dots"][0 if a == 0 and b == 0 else 2 if (a, b) == (1, 0) else 1] + (255,)
        out[k] = im
    return out
