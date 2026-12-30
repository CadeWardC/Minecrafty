"""Cars, shared by both editions: numbers, shapes, paint and sounds."""
import math, random
import numpy as np
from PIL import Image

# Speeds are in 1/1000 block per tick (900 = 18 blocks a second = 65 km/h). ram = damage at 1000. can = blocks one Fuel Can lasts.
# Seats and trunks are (left, up, forward) in blocks. The first seat is the driver's. grow = how many times its real size the Java model is drawn.
# zoom = how many blocks farther back the view from behind is than on foot, where it is 4
# accel, lift and pull are the most a speed or the nose changes in a tick: every change builds up and fades out (see ease in scripts/cars.js and car/ease on Java)
# Aircraft: climb = up and down, lift = how fast that builds up, pull = the same for a plane's nose at a speed of 1000, stall = a plane slower than this drops, turn = how fast the nose comes around
CARS = {
    "bike": dict(zoom=2, kind="car", name="Dirt Bike", tip="2 seats, quickest and thirsts for little", hp=80, max=1150, accel=19, brake=44, turn=64, ram=12, can=2000, cans=1, hull=1.3, box=(1.5, 1.7), nose=1.3, grow=2,
                 seats=[(0, .82, 0), (0, .92, -.62)], trunks=[], trunk_turn=0),
    "buggy": dict(zoom=3, kind="car", name="Scrap Buggy", tip="2 seats, fast and light", hp=150, max=950, accel=13, brake=40, turn=48, ram=24, can=1200, cans=2, hull=2.0, box=(2.1, 2.0), nose=1.7, grow=2,
                  seats=[(.32, .69, .06), (-.32, .69, .06)], trunks=[(0, .25, -1.0)], trunk_turn=0),
    "muscle": dict(zoom=4, kind="car", name="Muscle Car", tip="4 seats, fast and loud", hp=220, max=1100, accel=16, brake=42, turn=42, ram=34, can=900, cans=3, hull=2.1, box=(2.3, 1.9), nose=2.1, grow=2,
                   seats=[(.4, .56, .22), (-.4, .56, .22), (.4, .56, -.5), (-.4, .56, -.5)], trunks=[(0, .2, -1.5)], trunk_turn=0),
    "truck": dict(zoom=4, kind="car", name="Pickup Truck", tip="4 seats, tough, big trunk", hp=350, max=750, accel=9, brake=34, turn=36, ram=48, can=800, cans=4, hull=2.2, box=(2.3, 2.3), nose=2.15, grow=2,
                  seats=[(.45, .81, .42), (-.45, .81, .42), (.45, .81, -.28), (-.45, .81, -.28)], trunks=[(.45, .4, -1.35), (-.45, .4, -1.35)], trunk_turn=90),
    "van": dict(zoom=6, kind="car", name="Camper Van", tip="4 seats, room for everything you own", hp=300, max=700, accel=8, brake=32, turn=34, ram=44, can=850, cans=4, hull=2.2, box=(2.4, 2.7), nose=2.6, grow=2,
                seats=[(.48, .95, 1.1), (-.48, .95, 1.1), (.48, .95, .2), (-.48, .95, .2)], trunks=[(.45, .5, -1.0), (-.45, .5, -1.0), (.45, .5, -1.8), (-.45, .5, -1.8)], trunk_turn=0),
    "armored": dict(zoom=6, kind="car", name="Armored Truck", tip="6 seats, slow, crushes anything", hp=700, max=580, accel=6, brake=30, turn=30, ram=90, can=500, cans=5, hull=2.4, box=(2.6, 2.8), nose=2.75, grow=2.6,
                    seats=[(.52, 1.05, 1.15), (-.52, 1.05, 1.15), (.52, 1.05, .25), (-.52, 1.05, .25), (.52, 1.05, -.6), (-.52, 1.05, -.6)], trunks=[(.45, .6, -1.75), (-.45, .6, -1.75)], trunk_turn=0),
    "miner": dict(zoom=4, kind="car", name="Drill Rig", tip="2 seats and a drill. Drives through solid rock", drill=True, hp=200, max=360, accel=9, brake=40, turn=46, ram=30, can=900, cans=2, hull=2.0, box=(2.2, 2.3), nose=1.75, grow=2,
                  seats=[(.36, .8, .02), (-.36, .8, .02)], trunks=[(0, .5, 1.0 - 2.0)], trunk_turn=0),
    "ebike": dict(zoom=2, kind="car", name="Electric Dirt Bike", tip="2 seats, quiet and quick off the line. Charge it", electric=True, hp=80, max=1050, accel=24, brake=46, turn=64, ram=12, can=900, cans=1, hull=1.3, box=(1.5, 1.7), nose=1.3, grow=2,
                  seats=[(0, .82, 0), (0, .92, -.62)], trunks=[], trunk_turn=0),
    "ecar": dict(zoom=4, kind="car", name="Electric Car", tip="4 seats, quiet and quick off the line. Charge it", electric=True, hp=220, max=950, accel=20, brake=44, turn=44, ram=30, can=1500, cans=1, hull=2.1, box=(2.3, 2.1), nose=2.1, grow=2,
                 seats=[(.4, .62, .3), (-.4, .62, .3), (.4, .62, -.45), (-.4, .62, -.45)], trunks=[(0, .3, -1.35)], trunk_turn=0),
    "heli": dict(zoom=8, kind="heli", name="Scout Helicopter", tip="2 seats, lands anywhere", hp=180, max=950, accel=14, brake=30, turn=60, ram=10, can=1000, cans=3, climb=380, lift=12, hull=2.0, box=(2.4, 2.6), nose=2.1, grow=2.8,
                 seats=[(.38, .85, .75), (-.38, .85, .75)], trunks=[(0, .65, -1.2)], trunk_turn=0),
    "chopper": dict(zoom=12, kind="heli", name="Transport Helicopter", tip="6 seats, tough, carries a lot", hp=380, max=780, accel=9, brake=24, turn=40, ram=16, can=650, cans=5, climb=300, lift=8, hull=2.3, box=(2.8, 3), nose=3.0, grow=3.8,
                    seats=[(.48, .95, 1.75), (-.48, .95, 1.75), (.55, .95, .55), (-.55, .95, .55), (.55, .95, -.35), (-.55, .95, -.35)], trunks=[(.45, .6, -1.35), (-.45, .6, -1.35)], trunk_turn=0),
    "plane": dict(zoom=9, kind="plane", name="Scrap Plane", tip="2 seats, the fastest way to travel", hp=160, max=1400, accel=10, brake=26, turn=30, ram=16, can=2200, cans=2, stall=520, pull=6, hull=2.0, box=(2.2, 2.3), nose=3.0, grow=3,
                  seats=[(0, .8, .25), (0, .8, -.85)], trunks=[(0, .5, -1.75)], trunk_turn=0),
    "cargo": dict(zoom=16, kind="plane", name="Cargo Plane", tip="6 seats, carries a whole base", hp=420, max=1200, accel=7, brake=20, turn=19, ram=30, can=1200, cans=5, stall=560, pull=5, hull=2.4, box=(3, 3.2), nose=4.8, grow=4.6,
                  seats=[(.5, 1.0, 3.2), (-.5, 1.0, 3.2), (.6, 1.0, 1.8), (-.6, 1.0, 1.8), (.6, 1.0, .7), (-.6, 1.0, .7)], trunks=[(.48, .7, -.7), (-.48, .7, -.7), (.48, .7, -1.6), (-.48, .7, -1.6)], trunk_turn=0),
}
for d in CARS.values(): d["jerk"] = math.ceil(d["accel"] / 12)      # how fast the acceleration itself builds up
LAND = [k for k, d in CARS.items() if d["kind"] == "car"]; AIR = [k for k in CARS if k not in LAND]; ELECTRIC = [k for k in CARS if CARS[k].get("electric")]; BIKES = ("bike", "ebike"); DRILLS = [k for k in CARS if CARS[k].get("drill")]
# Electric ones are found broken and can't be built. One tap with everything on you repairs it. HUSH = percent closer that zombies have to be to notice who rides in one
NEEDS = {"ebike": dict(battery=1, copper_wire=4, circuit=1), "ecar": dict(battery=2, copper_wire=12, circuit=3)}
BROKEN = dict(hp=.15, after=.6, charge=.25, xp=15); HUSH = 50; CHARGE = .25      # health when found, and health and charge after the repair. CHARGE = what a Car Battery puts back in, for whoever is stranded
REVERSE = 260; DRAG = 5; ROLL = 40; NEAR = 12; GRIP = 600; CORNER = 450; SOFTEN = 20; BUMP = dict(hurts=450, free=350, per=16); RAM_FROM = 200; WEAR = 100          # rolling out costs DRAG + speed / ROLL a tick. NEAR = how early the acceleration fades. Faster than GRIP it turns wider, and in a sharp turn it slows down to CORNER by itself. SOFTEN = how fast it gives up speed it may not have. BUMP: a crash faster than hurts costs (speed - free) / per. ram from this speed on, 1 health lost every WEAR blocks
# The drill takes a layer 3 wide and 3 high, then the next one after this many ticks (hard = deepslate and ores). speed and slow = how fast it goes meanwhile. wear = blocks that cost one health,
# fuel = blocks of driving that one block of rock costs, from and to = how far ahead of the middle it reaches, steep = looking this far up or down (in degrees) makes it climb or go down
DRILL = dict(every=8, hard=15, speed=112, slow=62, wear=6, fuel=.4, to=1.0, steep=30, wide=1.35)
KIT = dict(fuel_can=16, repair_kit=8, steel=32, scrap=32)    # goes with /wl:kit_cars and /wl:kit_air
FIX = dict(repair_kit=100, steel=40, scrap=10)               # health given back by one of these
HITS = dict(ram=1, ram_tank=12, blast=20)                    # health a car loses
# Upgrades: used on a car, they stay on it, also when it is picked up. fits = what they go on
UPGRADES = {
    "spiked_ram":   dict(name="Spiked Ram", tip="Hits zombies far harder and spares the car", fits=[k for k in LAND if k not in (*BIKES, *DRILLS)]),
    "armor_plates": dict(name="Armor Plates", tip="The car takes half as much again", fits=[k for k in LAND if k not in BIKES]),
    "nitro":        dict(name="Nitro", tip="Jump or push forward twice for a boost", fits=[k for k in LAND if k not in DRILLS]),
    "roof_gun":     dict(name="Roof Gun", tip="Shoots by itself while someone is in the car. Load it with Rifle Ammo", fits=[k for k in LAND if k not in (*BIKES, *DRILLS)]),
}
RAMMER = dict(damage=1.6, spare=3)                           # spare: speed and health lost are divided by this
PLATES = .5                                                  # more health
NITRO = dict(top=1.4, push=3, last=60, rest=300, burn=3, twice=8)      # ticks. push: how much faster it speeds up, burn: fuel, twice: how soon the second push has to come
ROOF = dict(damage=8, range=24, rounds=256)                  # one shot every half second
KIT_UP = dict(spiked_ram=5, armor_plates=5, nitro=6, roof_gun=5, ammo_rifle=128)
# How aircraft fly. Angles in 1/10 degree, down is positive like the way you look
FLY = dict(idle=300, taxi=120, top=300,                      # a hovering helicopter burns this much fuel a tick; top speed on its skids; highest y
           jerk=1, near=12, stop=2, settle=8, save=28, save_jerk=4, fall=25, hug=40, rise=50,          # up and down build up by jerk a tick and fade near the goal, stopping again is a little quicker (stop, settle); faster still when catching a fall; falling without an engine; 1 to 6 blocks above the ground it comes down at (blocks + 1) * hug at most, and taking off it climbs at blocks * rise + 10 at most
           slowest=4, rotate=60, flare=12,                   # planes: the least the nose turns in a tick; nose up this far lifts the wheels off; above the ground the nose levels out by this much a block
           sink=250, soft_down=280, dead=450, wreck=900,                    # how fast it comes down with nobody in it, with a pilot at most, without fuel, broken
           flat=100, steep=450, tilt=120,                    # looking up or down less than this flies level; S while looking down more than this lands
           heave=70, up=350, down=550, jump=250, ease=110, drop=250, slope=16, airbrake=14, glide=4, dive=130,       # planes: how fast its way follows the nose, steepest climb and dive, climb with jump, come down with the down key (gentle enough to land with), nose when too slow, speed gained at 90 degrees down, S, drag, top speed in a dive in %
           calm=50, bend=.7, level=80, mild=80, ease_in=12, stick=.35,       # planes answer gently: looking this far to the side or up and down still flies straight, share of the turn rate, how much of the rest of the look counts in %, how softly turns and the nose come to rest, how far a stick has to be pushed to the side
           hard=300, soft=200, hurt=5, land=5, boom=14, chute=2400)    # landing faster than hard costs (speed - soft) / land. Crashing costs (speed - 200) / hurt. boom = damage to everyone inside, chute = ticks of slow falling after jumping out

# ---------------------------------------------------------------- shapes in pixels: x to the right, y up, the nose points at low z. (from, to, paint)
def wheel(x, z, r=5.5, w=4.5):
    x0, x1 = (x, x + w) if x > 0 else (x - w, x) if x < 0 else (-w / 2, w / 2); c = r
    return [((x0, c - r, z - r * .6), (x1, c + r, z + r * .6), "tire"), ((x0 + .1, c - r * .6, z - r), (x1 - .1, c + r * .6, z + r), "tire"), ((x0 + .05, c - r * .84, z - r * .84), (x1 - .05, c + r * .84, z + r * .84), "tire"),
            ((x0 - (.4 if x <= 0 else 0), c - r * .45, z - r * .45), (x1 + (.4 if x >= 0 else 0), c + r * .45, z + r * .45), "hub")]
def seat(x, y, z, w=8): return [((x - w / 2, y - 3, z - 4), (x + w / 2, y, z + 4), "seat"), ((x - w / 2, y, z + 4), (x + w / 2, y + 10, z + 6), "seat")]
def both(a, b, m): return [(a, b, m), ((-b[0], a[1], a[2]), (-a[0], b[1], b[2]), m)]
def posts(xs, zs, y0, y1, m, w=2): return [((x, y0, z), (x + w, y1, z + w), m) for x in xs for z in zs]
def cone(y, z, n=6, r=9, l=2.7): return [((-r * (1 - i / n), y - r * (1 - i / n), z - (i + 1) * l), (r * (1 - i / n), y + r * (1 - i / n), z - i * l), ("steel", "frame", "alu")[i % 3]) for i in range(n)]      # the drill, tip at low z
CONE = (14, -21)
BODY = {
    "miner": [((-13, 5, -17), (13, 9, 23), "frame"), ((-12, 9, 8), (12, 21, 23), "orange"), ((-10, 21, 10), (10, 22.4, 21), "steel"), ((-9, 11, 23), (9, 19, 23.6), "grille"), *both((9, 12, 23), (12, 15, 23.5), "brake"), *both((8.4, 22.4, 16), (10.8, 34, 18.4), "steel"),
              *both((11, 9, -10), (13.4, 16, 8), "orange"), ((-13, 9, -17), (13, 19, -10), "orange"), ((-11, 19, -16), (11, 20.4, -10), "steel"), ((-9, 5, -21), (9, 23, -17), "frame"), *both((9.4, 13, -18), (12.8, 17, -17), "light"), ((-9.4, 20.4, -13), (-3, 24, -11), "frame"),
              *posts((-13, 11), (-10, 6), 16, 35, "steel"), ((-13.4, 35, -11), (13.4, 37, 9), "orange"), *both((5, 37, -11), (9.4, 40.4, -8.4), "light"), *[(( -13.3 + i * 5.4, 9.2, -17.3), (-11 + i * 5.4, 18.8, -17), "tire") for i in range(5) if i not in (1, 2, 3)],
              *both((16.6, 3, -9), (17.4, 5, 10), "steel"), *seat(-5.7, 11.8, 0, 9.4), *seat(5.7, 11.8, 0, 9.4)],
    "buggy": [((-10, 5, -23), (10, 8, 25), "frame"), ((-9, 8, -23), (9, 13, -9), "rust"), ((-6, 13, -21), (6, 14.5, -11), "steel"), ((-7, 8.5, -23.6), (7, 12.5, -23), "grille"), ((-12, 5, -27), (12, 9, -24.5), "steel"), ((-8, 6, -24.5), (-6, 8, -23), "frame"), ((6, 6, -24.5), (8, 8, -23), "frame"),
              ((-9, 9.5, -24.4), (-6, 12.5, -23.4), "light"), ((6, 9.5, -24.4), (9, 12.5, -23.4), "light"),
              ((-12, 7, -9), (-10, 13, 7), "rust"), ((10, 7, -9), (12, 13, 7), "rust"), ((-10, 8, -9), (10, 15, -7), "frame"), ((-7.2, 14, -7), (-3, 18, -6), "frame"),
              ((-12, 4.5, 7), (12, 17, 25), "rust"), ((-9, 17, 9), (9, 18, 23), "steel"), ((-3, 11, 25), (3, 14, 25.6), "frame"), ((-11, 13, 25), (-8, 15, 25.6), "brake"), ((8, 13, 25), (11, 15, 25.6), "brake"), ((-8, 4, 25), (-6, 6, 27), "steel"),
              *[((x, y, z), (x + 1.6, 33, z + 1.6), "steel") for x in (-12, 10.4) for y, z in ((13, -9), (17, 7))], *[((x, 33, -9), (x + 1.6, 34.6, 8.6), "steel") for x in (-12, 10.4)], *[((-10.4, 33, z), (10.4, 34.6, z + 1.6), "steel") for z in (-9, 7)], ((-9, 34.6, -9.4), (-5, 37.6, -7), "light"), ((5, 34.6, -9.4), (9, 37.6, -7), "light"),
              *seat(-5.1, 11, -1, 8.4), *seat(5.1, 11, -1, 8.4)],
    "truck": [((-13, 6, -31), (13, 9, 33), "frame"), ((-13, 9, -30), (13, 18, -14), "olive"), ((-9, 18, -28), (9, 19.2, -17), "steel"), ((-9, 10, -30.6), (9, 17, -30), "grille"), ((-13, 12, -31), (-10, 16, -30), "light"), ((10, 12, -31), (13, 16, -30), "light"),
              ((-17, 2.5, -35), (17, 12, -33.5), "steel"), ((-17, 2.5, -36.4), (17, 5, -35), "frame"), ((-9, 6, -33.5), (-7, 9, -31), "frame"), ((7, 6, -33.5), (9, 9, -31), "frame"),
              ((-16, 7, -14), (-14, 18, 11), "olive"), ((14, 7, -14), (16, 18, 11), "olive"), ((-14, 9, -14), (14, 19, -12), "frame"), ((-9.4, 18, -12), (-5, 22, -11), "frame"), ((-14, 9, 9), (14, 24, 11), "olive"),
              *[((x, y, z), (x + 2, 36, z + 2), "olive") for x in (-16, 14) for y, z in ((18, -14), (18, -1.6), (18, 9))], ((-16, 36, -14), (16, 38, 11), "olive"), ((-12, 38, -13), (-8, 41, -10.5), "light"), ((8, 38, -13), (12, 41, -10.5), "light"), ((-5, 38, -4), (5, 40, 6), "steel"),
              ((-14.6, 16.4, -4), (-16.4, 17.2, -1), "steel"), ((16.4, 16.4, -4), (14.6, 17.2, -1), "steel"), ((-17, 5.5, 11), (17, 19, 35), "olive"), ((-15.4, 19, 13), (15.4, 21, 33.5), "tarp"), ((-12, 21, 15), (-2, 25, 25), "crate"), ((1, 21, 20), (11, 24, 31), "tarp"),
              ((-9, 9, 35), (9, 15, 35.6), "frame"), ((-15.5, 11, 35), (-12, 15, 35.6), "brake"), ((12, 11, 35), (15.5, 15, 35.6), "brake"),
              *[b for x in (-7.2, 7.2) for z in (-7, 4) for b in seat(x, 13, z - .7, 10)[:2]]],
    "bike": [((-1.5, 9, -10), (1.5, 12, 14), "frame"), ((-3.5, 7, -7), (3.5, 14, 5), "steel"), ((-4, 14, -10), (4, 19, 0), "red"), ((-3.4, 14.5, 0), (3.4, 16.5, 17), "seat"), ((-2.6, 13, 14), (2.6, 16, 22), "red"), ((-1.6, 16, 21), (1.6, 18, 22.4), "brake"),
             ((-2.8, 6, -16), (-1.8, 22, -13.6), "steel"), ((1.8, 6, -16), (2.8, 22, -13.6), "steel"), ((-3, 12.6, -20), (3, 13.6, -9.5), "red"), ((-9, 22, -12), (9, 23.4, -10.4), "frame"), ((-10, 21.8, -12.2), (-6.5, 23.6, -10.2), "tire"), ((6.5, 21.8, -12.2), (10, 23.6, -10.2), "tire"),
             ((-3, 18, -17), (3, 23, -13.8), "frame"), ((-2.4, 18.6, -17.5), (2.4, 22.4, -17), "light"), ((-2.8, 5.5, 5), (-1.8, 7.5, 16), "steel"), ((1.8, 5.5, 5), (2.8, 7.5, 16), "steel"), ((3.2, 7, 4), (5.4, 9.4, 20), "steel"), ((-6, 5, -2), (6, 6.2, 0), "frame"), ((-5.5, 9, 9), (5.5, 10, 10.6), "frame")],
    "muscle": [((-14, 4, -33), (14, 7, 33), "frame"), ((-15, 7, -34), (15, 16, -9), "red"), ((-4, 16, -33), (4, 16.5, -9), "white"), ((-5, 16.5, -27), (5, 20, -17), "steel"), ((-3.6, 17, -27.4), (3.6, 19.4, -27), "grille"), ((-10, 8, -34.6), (10, 14, -34), "grille"), ((-14.4, 9, -34.8), (-10.4, 13, -34), "light"), ((10.4, 9, -34.8), (14.4, 13, -34), "light"), ((-15.4, 4, -36), (15.4, 7.4, -33), "steel"),
               *both((13, 7, -9), (15, 16, 15), "red"), *both((15, 8, -8), (15.4, 9.4, 14), "white"), ((-13, 7, -9), (13, 16, -7.6), "frame"), ((-9, 15, -7.6), (-4, 19, -6.6), "frame"), ((-15, 7, 14), (15, 17, 34), "red"), ((-4, 17, 15), (4, 17.5, 34), "white"), *both((10, 17, 30), (12, 21, 32), "frame"), ((-15, 21, 28.6), (15, 22.4, 34), "red"),
               ((-13, 9, 34), (13, 14, 34.5), "frame"), *both((8, 10, 34.3), (13, 13, 34.8), "brake"), ((-15.4, 4, 33), (15.4, 7.4, 36), "steel"), *both((13, 16, -8), (14.8, 30, -6), "red"), *both((13, 16, 11), (14.8, 30, 14), "red"), ((-14.8, 30, -8), (14.8, 32, 14), "red"), ((-4, 32, -8), (4, 32.5, 14), "white"), ((-13, 16, -7.6), (13, 30, -7.2), "glass"), ((-13, 17, 12), (13, 30, 12.4), "glass"), *both((15, 5, 2), (17, 7, 20), "steel"),
               *[b for x in (-6.4, 6.4) for z in (-3.5, 8) for b in seat(x, 9, z, 9)[:2 if z < 0 else 1]]],
    "ebike": [((-1.5, 9, -10), (1.5, 12, 14), "frame"), ((-4.2, 6, -7), (4.2, 14, 6), "cell"), ((-4.4, 11.4, -7.2), (4.4, 12.6, 6.2), "volt"), ((-3.6, 14, -10), (3.6, 18, 1), "white"), ((-3.8, 15.4, -10.2), (3.8, 16.6, -1), "volt"), ((-3, 14, 1), (3, 16, 17), "seat"), ((-2.4, 13, 14), (2.4, 16, 22), "white"), ((-1.6, 16, 21), (1.6, 18, 22.4), "brake"),
              ((-2.8, 6, -16), (-1.8, 22, -13.6), "alu"), ((1.8, 6, -16), (2.8, 22, -13.6), "alu"), ((-3, 12.6, -20), (3, 13.6, -9.5), "white"), ((-9, 22, -12), (9, 23.4, -10.4), "frame"), ((-10, 21.8, -12.2), (-6.5, 23.6, -10.2), "tire"), ((6.5, 21.8, -12.2), (10, 23.6, -10.2), "tire"),
              ((-3.4, 17, -17), (3.4, 23, -13.8), "white"), ((-2.8, 20.6, -17.5), (2.8, 21.8, -17), "light"), ((-2.8, 5.5, 5), (-1.8, 7.5, 16), "alu"), ((1.8, 5.5, 5), (2.8, 7.5, 16), "alu"), ((-6, 5, -2), (6, 6.2, 0), "frame"), ((-5.5, 9, 9), (5.5, 10, 10.6), "frame"), ((-1.4, 23.4, -12), (1.4, 24.4, -10.4), "volt")],
    "ecar": [((-14, 4, -31), (14, 7, 32), "frame"), ((-15, 6, -32), (15, 14, -13), "white"), ((-14, 14, -29), (14, 16, -12), "white"), ((-15.2, 8, -33), (15.2, 12, -31), "white"), ((-9, 5, -33.4), (9, 7.6, -32), "frame"), *both((8.6, 9.6, -33.6), (14.6, 11.2, -33), "light"), ((-8.6, 10, -33.4), (8.6, 10.8, -33), "volt"),
             *both((13, 6, -13), (15, 17, 16), "white"), *both((15, 6.4, -12), (15.4, 8, 15), "volt"), *both((15, 13, -6), (15.5, 13.8, -3), "alu"), *both((15, 13, 6), (15.5, 13.8, 9), "alu"), ((-13, 6, -13), (13, 16.6, -11.4), "frame"), ((-9, 15, -11.4), (-4, 19.4, -10.4), "frame"), ((-3, 16, -11.4), (3, 19.6, -10.9), "volt"),
             ((-15, 6, 16), (15, 17, 32), "white"), ((-13, 17, 17), (13, 24, 30), "white"), ((-15.2, 8, 32), (15.2, 12, 34), "white"), ((-14.4, 14, 32), (14.4, 15.4, 32.6), "brake"), ((-6, 9, 34), (6, 11, 34.4), "frame"),
             *both((13, 17, -11), (14.8, 32, -9), "white"), *both((13, 17, 3), (14.6, 32, 5), "frame"), *both((13, 17, 17), (14.8, 32, 20), "white"), ((-14.8, 32, -11), (14.8, 34, -8), "white"), ((-14.8, 32, 14), (14.8, 34, 21), "white"), *both((12.4, 32, -8), (14.8, 34, 14), "white"), ((-12.4, 33, -8), (12.4, 33.4, 14), "glass"), ((-13, 17, -10.6), (13, 32, -10.2), "glass"), ((-13, 24, 18.4), (13, 32, 18.8), "glass"), *both((15, 17, -9), (17.4, 19.6, -6.6), "white"),
             *[b for x in (-6.4, 6.4) for z in (-4.8, 7.2) for b in seat(x, 9.9, z, 9)[:2]]],
    "van": [((-14, 5, -40), (14, 8, 38), "frame"), ((-15, 8, -41), (15, 21, -30), "cream"), ((-9, 10, -41.6), (9, 17, -41), "grille"), *both((10, 12, -41.8), (14, 16, -41), "light"), ((-15.6, 5, -43), (15.6, 8.6, -40), "steel"), ((-14, 8, -30), (14, 21, -28.6), "frame"), ((-10, 20, -28.6), (-5, 24, -27.6), "frame"),
            *both((14, 8, -30), (16, 21, 38), "cream"), *both((16, 12, -29), (16.4, 16, 37), "orange"), *both((14, 21, 6), (16, 41, 38), "cream"), *both((16, 25, 16), (16.4, 35, 30), "steel"), *both((14, 21, -30), (16, 41, -28), "cream"), *both((14, 21, -12), (16, 41, -10), "cream"), ((-16, 41, -31), (16, 44, 38), "cream"), ((-14, 8, 8), (14, 41, 9.4), "frame"),
            ((-14, 21, -29.6), (14, 41, -29.2), "glass"), ((-14, 8, 36), (14, 41, 38), "cream"), ((-.5, 9, 38), (.5, 40, 38.4), "frame"), *both((3, 25, 38), (12, 36, 38.4), "frame"), *both((12, 12, 38), (15, 17, 38.6), "brake"), ((-15.6, 5, 37), (15.6, 8.6, 41), "steel"),
            ((-12, 44, 0), (12, 48, 26), "tarp"), ((-10, 48, 4), (0, 53, 14), "crate"), ((2, 48, 8), (11, 51, 24), "seat"), *posts((-13, 12), (-4, 30), 44, 46, "steel", 1), *[b for x in (-7.6, 7.6) for z in (-17.6, -3.2) for b in seat(x, 15.2, z, 10)]],
    "armored": [((-15, 7, -42), (15, 11, 44), "frame"), ((-16, 11, -44), (16, 25, -26), "army"), ((-11, 25, -42), (11, 26.4, -28), "steel"), ((-10, 13, -44.8), (10, 22, -44), "grille"), *both((11, 14, -45), (15, 18, -44), "light"), ((-19, 4, -50), (19, 16, -47), "steel"), ((-19, 16, -49), (-15, 21, -47), "steel"), ((15, 16, -49), (19, 21, -47), "steel"), *[((x, 7, -52), (x + 2, 12, -50), "steel") for x in (-16, -8, -1, 6, 14)], *both((8, 7, -47), (11, 11, -43), "frame"),
                *both((16, 9, -26), (18.5, 27, 22), "army"), *both((18.5, 12, -24), (19.3, 24, -8), "steel"), *both((18.5, 12, -4), (19.3, 24, 12), "steel"), *both((16, 36, -26), (18.5, 44, 22), "army"), *both((16, 27, -26), (18.5, 36, -23), "army"), *both((16, 27, -8), (18.5, 36, -4), "army"), *both((16, 27, 8), (18.5, 36, 12), "army"), ((-16, 11, -26), (16, 25, -24.4), "frame"), ((-16, 25, -26), (16, 28, -24), "army"), ((-16, 37, -26), (16, 44, -24), "army"), *[((x, 28, -25.6), (x + 1, 37, -25), "steel") for x in (-12, -7, -2, 3, 8, 13)],
                ((-18.5, 44, -26), (18.5, 47, 46), "army"), ((-18.5, 9, 22), (18.5, 44, 46), "army"), *both((18.5, 16, 26), (19.3, 38, 42), "steel"), ((-12, 14, 46), (12, 40, 46.8), "steel"), ((-.6, 14, 46.8), (.6, 40, 47.2), "frame"), *both((13, 14, 46), (17, 18, 46.8), "brake"), ((-19, 5, 45), (19, 9, 49), "steel"),
                ((-8, 47, -8), (8, 50, 8), "steel"), *both((8, 50, -9), (9.4, 56, 9), "army"), ((-9, 50, -10), (9, 56, -8.6), "army"), ((-1, 52, -24), (1, 54, -8), "frame"), ((-12, 47, 18), (12, 53, 40), "tarp"), *[b for x in (-8.3, 8.3) for z in (-18.4, -4, 9.6) for b in seat(x, 16.8, z, 11)]],
    "heli": [*both((13, 0, -30), (15.4, 2.4, 22), "steel"), *both((13, 1, -33), (15.4, 5, -30), "steel"), *both((12, 2, -18), (14, 9, -16), "steel"), *both((12, 2, 10), (14, 9, 12), "steel"), ((-12, 7, -28), (12, 10, 14), "frame"), ((-10, 8, -36), (10, 17, -28), "olive"), ((-6, 9, -40), (6, 15, -36), "olive"), ((-3, 5.4, -37), (3, 8, -33), "light"),
             *both((12, 7, -28), (13.6, 17, 14), "olive"), ((-11, 17, -29.4), (11, 20, -28), "olive"), ((-9, 17, -28), (9, 21, -25), "frame"), ((-11, 20, -28.6), (11, 39, -28.2), "glass"), *both((11.6, 17, -28), (13.4, 39, -26.4), "olive"), *both((11.6, 17, -6), (13.4, 39, -3), "olive"), *both((11.6, 17, 6), (13.4, 39, 14), "olive"), ((-13.4, 39, -29), (13.4, 42, 16), "olive"),
             ((-12, 10, 6), (12, 39, 8), "frame"), ((-12, 8, 8), (12, 36, 30), "olive"), *both((12, 24, 12), (13, 33, 24), "grille"), ((-8, 42, -8), (8, 48, 22), "steel"), ((-7, 43, -8.6), (7, 47, -8), "grille"), ((-1.6, 48, -1.6), (1.6, 54, 1.6), "frame"), ((-5, 48, 14), (-2, 51, 25), "frame"), ((2, 48, 14), (5, 51, 25), "frame"),
             ((-6, 22, 30), (6, 34, 38), "olive"), ((-3.4, 25, 38), (3.4, 32, 58), "olive"), ((-3.5, 26, 47), (3.5, 31, 49), "orange"), ((-1, 28, 51), (1, 49, 59), "orange"), ((-14, 28, 44), (14, 29.4, 50), "olive"), ((-1, 20, 54), (1, 28, 58), "orange"), *seat(-6, 12.6, -13, 9), *seat(6, 12.6, -13, 9)],
    "chopper": [*both((17, 0, -36), (20, 3, 28), "steel"), *both((14, 3, -24), (18, 9, -21), "steel"), *both((14, 3, 16), (18, 9, 19), "steel"), ((-17, 7, -40), (17, 11, 40), "frame"), ((-14, 8, -50), (14, 19, -40), "army"), ((-9, 9, -55), (9, 17, -50), "army"), ((-4, 5, -50), (4, 8, -44), "light"), *both((17, 7, -40), (18.6, 19, -22), "army"), *both((17, 7, -22), (18.6, 12, 14), "army"),
                ((-15, 19, -42), (15, 23, -39), "frame"), ((-15, 23, -41), (15, 43, -40.6), "glass"), *both((15.4, 19, -41), (18.4, 43, -38), "army"), *both((15.4, 12, -20), (18.4, 43, -16), "army"), *both((15.4, 12, 13), (18.4, 43, 17), "army"), ((-18.4, 43, -42), (18.4, 47, 40), "army"), ((-17, 11, 14), (17, 43, 16), "frame"), ((-18.4, 7, 16), (18.4, 43, 40), "army"), *both((18.4, 22, 20), (18.8, 32, 30), "white"), *both((18.8, 26, 20.6), (19.1, 28, 29.4), "red"), *both((18.8, 22.6, 24), (19.1, 31.4, 26), "red"),
                ((-11, 47, -18), (11, 55, 30), "steel"), *both((3, 48, -18.8), (9, 54, -18), "grille"), *both((11, 48, 10), (15, 53, 32), "frame"), ((-2.4, 55, -2.4), (2.4, 62, 2.4), "frame"), ((-12, 24, 40), (12, 43, 50), "army"), ((-6, 29, 50), (6, 41, 78), "army"), ((-6.2, 31, 62), (6.2, 39, 65), "white"), ((-1.6, 34, 70), (1.6, 66, 82), "army"), ((-1.8, 58, 70), (1.8, 62, 82), "white"), ((-22, 36, 66), (22, 38, 76), "army"),
                *both((20, 13, -4), (24, 15, 8), "steel"), *[b for x in (-7.7, 7.7) for b in seat(x, 15.2, -28, 10)], *[b for x in (-8.8, 8.8) for z in (-8.8, 5.6) for b in seat(x, 15.2, z, 10)]],
    "plane": [((-10, 8, -34), (10, 12, 24), "frame"), *both((9, 10, -34), (11, 24, 24), "red"), ((-9, 10, -34), (9, 24, -16), "red"), ((-9, 10, 18), (9, 24, 24), "red"), ((-9, 10, 6), (9, 24, 7), "frame"), ((-9, 9, -46), (9, 24, -34), "steel"), ((-7, 11, -46.6), (7, 22, -46), "grille"), *[((x, 24, z), (x + 2, 27, z + 3), "frame") for x in (-7, 5) for z in (-44, -39)], ((-2, 14.5, -49), (2, 18.5, -46), "frame"),
              ((-8, 10, 24), (8, 24, 40), "red"), ((-5, 14, 40), (5, 23, 56), "red"), ((-3, 17, 56), (3, 22, 68), "red"), ((-7, 24, -20), (7, 26, -17), "frame"), ((-8, 24, -17), (8, 32, -16.6), "glass"), ((-8.2, 14, 41.4), (8.2, 23, 41.8), "white") if 0 else ((-8.2, 12, 34), (8.2, 24.2, 37), "white"),
              ((-66, 9, -24), (-11, 11, -4), "olive"), ((11, 9, -24), (66, 11, -4), "olive"), ((-68, 45, -28), (68, 47.4, -8), "olive"), *both((50, 45, -28.2), (58, 47.6, -7.8), "white"), *both((58, 11, -22), (60, 45, -20), "steel"), *both((58, 11, -10), (60, 45, -8), "steel"), *both((30, 11, -22), (32, 45, -20), "steel"), *both((30, 11, -10), (32, 45, -8), "steel"), *both((9, 24, -24), (11, 45, -22), "steel"), *both((9, 24, -12), (11, 45, -10), "steel"), ((-9, 41, -20), (9, 45, -12), "tarp"),
              ((-1, 22, 54), (1, 44, 68), "red"), ((-1.2, 36, 54), (1.2, 40, 68), "white"), ((-26, 20, 56), (26, 22, 68), "olive"), *both((11, 4, -19), (15, 9, -15), "steel"), ((-1, 6, 60), (1, 17, 62), "steel"), *seat(0, 12, -4, 11), *seat(0, 12, 13.6, 11)],
    "cargo": [((-17, 8, -62), (17, 12, 40), "frame"), ((-14, 10, -74), (14, 28, -62), "alu"), ((-9, 12, -80), (9, 24, -74), "alu"), *both((9.4, 13, -74.8), (13, 17, -74), "light"), ((-15, 28, -66), (15, 31, -61), "frame"), ((-15, 31, -64), (15, 45, -63.6), "glass"), *both((17, 8, -62), (19, 25, 40), "alu"), *both((19, 17, -60), (19.4, 21, 40), "orange"), *both((17, 38, -62), (19, 46, 40), "alu"), *[b for z in (-64, -44, -25, -6, 4) for b in both((17, 25, z), (19, 38, z + 4), "alu")], ((-19, 46, -64), (19, 49, 40), "alu"),
              ((-17, 12, 2), (17, 46, 4), "frame"), ((-19, 8, 4), (19, 46, 40), "alu"), ((-14, 16, 40), (14, 47, 60), "alu"), ((-9, 26, 60), (9, 47, 84), "alu"), ((-5, 34, 84), (5, 46, 98), "alu"), ((-1.8, 46, 74), (1.8, 88, 98), "alu"), ((-2, 72, 74), (2, 80, 98), "orange"), ((-42, 46, 80), (42, 49, 98), "alu"),
              ((-110, 49, -30), (110, 53, 0), "alu"), ((-110, 52, -30.2), (110, 53.4, -26), "frame"), *both((92, 48.8, -30.2), (100, 53.6, .2), "orange"), *both((40, 36, -44), (54, 49, -6), "steel"), *both((41, 37, -44.6), (53, 48, -44), "grille"), *both((45, 40.5, -47), (49, 44.5, -44), "frame"), *both((54, 42, -34), (57, 45, -10), "frame"), *both((17, 6, -2), (24, 18, 10), "alu"), ((-2, 10, -54), (2, 14, -46), "steel"),
              *[b for x in (-8, 8) for b in seat(x, 16, -51.2, 10)], *[b for x in (-9.6, 9.6) for z in (-28.8, -11.2) for b in seat(x, 16, z, 10)]],
}
WHEELS = {"miner": [(x, z, 6, 4.5) for x in (-12, 12) for z in (-11, 13)], "bike": [(0, -15, 7, 3.4), (0, 15, 7, 3.8)], "ebike": [(0, -15, 7, 3), (0, 15, 7, 3.4)], "ecar": [(x, z, 6, 4.5) for x in (-11.6, 11.6) for z in (-22, 23)], "buggy": [(x, z, 5.5, 4.5) for x in (-11.5, 11.5) for z in (-16, 16)], "muscle": [(x, z, 6, 4.5) for x in (-11.6, 11.6) for z in (-21, 23)], "truck": [(x, z, 6.5, 4.5) for x in (-14.5, 14.5) for z in (-22, 23)],
          "van": [(x, z, 6, 4.5) for x in (-12.5, 12.5) for z in (-27, 25)], "armored": [(x, z, 8, 6) for x in (-14.5, 14.5) for z in (-32, 14, 33)], "heli": [], "chopper": [], "plane": [(-12, -17, 6, 4), (12, -17, 6, 4), (0, 61, 3, 2)], "cargo": [(-20, 4, 7, 6), (20, 4, 7, 6), (0, -50, 6, 5)]}
# blades that turn: (axis, middle, length, width). Java shows a spinning picture while the engine runs, Bedrock turns them
BLADES = {"heli": [("y", (0, 54.6, 0), 57, 5), ("x", (2.6, 40, 55), 10, 2.4)], "chopper": [("y", (0, 62.8, 0), 82, 7), ("x", (3.4, 60, 76), 15, 3)], "plane": [("z", (0, 16.5, -48.6), 15.5, 2.6)], "cargo": [("z", (x, 42.5, -46.6), 21, 3.4) for x in (-47, 47)]}
def blade(axis, m, n, w):
    """The still blades: a cross for the rotors, one blade for a propeller."""
    i = "xyz".index(axis); p, q = [j for j in range(3) if j != i]; out = []
    for l, s in ((p, q), (q, p))[:1 if axis == "z" else 2]: a, b = list(m), list(m); a[l] -= n; b[l] += n; a[s] -= w / 2; b[s] += w / 2; a[i] -= .5; b[i] += .5; out.append((tuple(a), tuple(b), "frame"))
    return out
def shapes(k):
    """Every box of a vehicle at rest: (name of the moving part or None, where it turns, boxes)"""
    return [(None, (0, 0, 0), BODY[k])] + [(f"wheel{i}", (0, r, z), wheel(x, z, r, w)) for i, (x, z, r, w) in enumerate(WHEELS[k])] + [(f"blade{i}", b[1], blade(*b)) for i, b in enumerate(BLADES.get(k, ()))] + ([("drill", (0, *CONE), cone(*CONE))] if k in DRILLS else [])
BODY = {k: [(tuple(min(p, q) for p, q in zip(a, b)), tuple(max(p, q) for p, q in zip(a, b)), t) for a, b, t in BODY[k]] for k in CARS}
ALL = {k: [b for _, _, bs in shapes(k) for b in bs] for k in CARS}
COL = dict(frame=(52, 54, 60), steel=(136, 146, 158), rust=(176, 92, 44), olive=(104, 116, 74), tire=(34, 34, 38), hub=(150, 154, 162), seat=(92, 58, 44), grille=(40, 42, 48), light=(250, 228, 150), brake=(190, 34, 30), tarp=(120, 108, 78), crate=(138, 98, 58),
           red=(158, 44, 38), white=(214, 210, 198), cream=(206, 192, 158), orange=(204, 112, 40), army=(84, 92, 70), alu=(166, 170, 172), glass=(196, 224, 236), blue=(46, 108, 206), cell=(58, 66, 78), volt=(64, 206, 214))
FACES = ("north", "south", "east", "west", "up", "down"); SHEET = {k: 512 if k in AIR or k == "armored" else 256 for k in CARS}; BIG = ("rust", "olive", "steel", "red", "cream", "army", "alu")
def size(a, b): s = [b[i] - a[i] for i in range(3)]; return dict(north=(s[0], s[1]), south=(s[0], s[1]), east=(s[2], s[1]), west=(s[2], s[1]), up=(s[0], s[2]), down=(s[0], s[2]))
def panel(mat, w, h, face, r):
    """One painted side of a box."""
    im = Image.new("RGBA", (w, h)); px = im.load(); c = COL[mat]; k = dict(up=1.12, down=.6, north=1, south=.94, east=.9, west=.9)[face]
    j = dict(light=3, hub=5, tire=4).get(mat, 7); big = w > 4 and h > 3 and mat in BIG
    for x in range(w):
        for y in range(h):
            n = r.randint(-j, j) + (16 if y == 0 and h > 2 else -14 if y == h - 1 and h > 2 else 0) - (8 if big and x in (0, w - 1) else 0)
            if mat == "grille" and x % 2: n += 34
            if mat == "tire" and face in ("north", "south", "up") and y % 2: n += 12
            if mat == "crate" and (y % 4 == 3 or x in (0, w - 1)): n -= 34
            if mat == "seat" and x % 4 == 3: n -= 14
            if mat == "tarp" and (x + y) % 6 == 0: n -= 10
            px[x, y] = tuple(max(0, min(255, int(q * k) + n)) for q in c) + (255,)
    if mat == "glass":                                                         # a frame and a few scratches to see through
        for x in range(w):
            for y in range(h):
                if not ((x + y) % 17 in (0, 1) and 2 < y < h - 2 and r.random() < .8 or y in (0, h - 1)): px[x, y] = (0, 0, 0, 0)
    if big:                                                                    # patches of rust and bare metal, scratches
        for _ in range(max(1, w * h // 55)):
            x, y, bad = r.randrange(w), r.randrange(h), dict(rust=(112, 58, 34), olive=(134, 74, 42), steel=(140, 84, 52), red=(108, 60, 44), cream=(150, 104, 66), army=(116, 74, 46), alu=(132, 104, 84))[mat]
            for _ in range(r.randint(3, 9)):
                if 0 <= x < w and 0 <= y < h: px[x, y] = tuple(max(0, min(255, int(q * k) + r.randint(-10, 10))) for q in bad) + (255,)
                x += r.randint(-1, 1); y += r.randint(-1, 1)
        for x in range(1, w - 1, 5):
            if face in ("up", "east", "west") and w > 9 and h > 5: px[x, 1] = tuple(min(255, q + 60) for q in c) + (255,)       # rivets
    if mat == "hub" and w > 3: px[w // 2, h // 2] = (60, 62, 70, 255)
    return im
# upgrades: front bumper (z, half width, low y, high y), sides (x, low z, high z, low y, high y), rack for the bottles at the back (z, y, half width), roof (y, z)
SPOTS = {"buggy": ((-27, 12, 5, 10), (12, -9, 7, 6, 17), (25.6, 9, 9), (34.6, 0)), "muscle": ((-34.8, 15, 5, 12), (17, -9, 24, 6, 15), (34, 12, 11), (32.5, 3)), "ecar": ((-33.4, 15, 5, 12), (15.5, -11, 15, 6, 15), (34.4, 10, 11), (34, 3)), "truck": ((-36.4, 16, 3, 12), (17, -10, 34, 6, 17), (35.6, 8, 12), (40, 1)),
         "van": ((-40, 15.8, 4.8, 13), (16.4, -28, 37, 7, 19), (41, 9, 11), (48, -14)), "armored": ((-52, 18, 4, 14), (19.3, -26, 36, 8, 25), (49, 8, 14), (56, 0))}
def bottle(x0, x1, y, z, w=4.4): return [((x0, y, z), (x1, y + w, z + w), "blue"), ((x0 - 1.2, y + w / 2 - .8, z + w / 2 - .8), (x0, y + w / 2 + .8, z + w / 2 + .8), "alu"), (((x0 + x1) / 2 - 1.5, y - .15, z - .15), ((x0 + x1) / 2 + 1.5, y + w + .15, z + w + .15), "white")]
def extras(k):
    """The upgrades of a car: (name, where it turns, boxes). The gun points at low z."""
    if k in BIKES: return [("nitro", (0, 0, 0), [((3.2, 9, 3), (7.2, 13, 15), "blue"), ((4.4, 10.2, 1.8), (6, 11.8, 3), "alu"), ((3, 8.8, 8), (7.4, 13.2, 10), "white")])]
    if k in DRILLS: return [("plates", (0, 0, 0), [b for i in range(2) for b in both((13.4, 9.5, -9.6 + i * 9), (14.6, 18, -1 + i * 9), "steel")])]
    (z, w, y0, y1), (x, z0, z1, s0, s1), (rz, ry, rw), (top, gz) = SPOTS[k]; n = 5; mid = (y0 + y1) / 2; far = .69 if k == "van" else 1      # a Java model of the van has no room for longer spikes
    ram = [((-w, y0, z - 3.1), (w, y1, z - 1), "steel"), ((-w + 3, mid - 1, z - 1), (-w + 5, mid + 1, z + 1), "frame"), ((w - 5, mid - 1, z - 1), (w - 3, mid + 1, z + 1), "frame")]
    for i in range(n):
        c = -w + 2 + i * (2 * w - 4) / (n - 1)
        for a, r in ((0, 1.5), (2.4, 1), (4.6, .5)): ram.append(((c - r, mid - r, z - 3 - (2.6 + a) * far), (c + r, mid + r, z - 3 - a * far), "alu"))
    side = [((x, s0, z0 + i * (z1 - z0) / 3 + .5), (x + 1.2, s1, z0 + (i + 1) * (z1 - z0) / 3 - .5), "steel") for i in range(3)]; plates = side + [((-b[0], a[1], a[2]), (-a[0], b[1], b[2]), m) for a, b, m in side]
    gun = [((-2.5, 0, -2.5), (2.5, 3, 2.5), "frame"), ((-3.5, 3, -5), (3.5, 9, 6), "army"), ((-2.8, 5, -17), (-1.2, 6.6, -5), "steel"), ((1.2, 5, -17), (2.8, 6.6, -5), "steel"), ((3.5, 3, -2), (6.5, 8, 4), "crate"), ((-1, 9, -3), (1, 10.5, -1), "red")]
    return [("ram", (0, 0, 0), ram), ("plates", (0, 0, 0), plates), ("nitro", (0, 0, 0), bottle(-rw, -1, ry, rz) + bottle(2, rw + 1, ry, rz)),
            ("mount", (0, 0, 0), [((-4.5, top, gz - 4.5), (4.5, top + 1, gz + 4.5), "frame")]), ("gun", (0, top + 1, gz), [((a[0], a[1] + top + 1, a[2] + gz), (b[0], b[1] + top + 1, b[2] + gz), m) for a, b, m in gun])]
MORE = {k: [b for _, _, bs in extras(k) for b in bs] for k in LAND}
def paint(k, boxes=None):
    """Texture sheet of a car and where every side of every box sits on it: (sheet, [{face: (u, v, w, h)}])"""
    boxes = boxes or ALL[k]; r = random.Random(k); S = SHEET[k]; im = Image.new("RGBA", (S, S)); todo, at = [], [{} for _ in boxes]
    for i, (a, b, m) in enumerate(boxes):
        for f, (w, h) in size(a, b).items(): todo.append((max(1, round(h)), max(1, round(w)), i, f, m))
    x = y = row = 0
    for h, w, i, f, m in sorted(todo, reverse=True):
        if x + w > S: x, y, row = 0, y + row, 0
        assert y + h <= S, f"the texture sheet of {k} is full"
        im.paste(panel(m, w, h, f, r), (x, y)); at[i][f] = (x, y, w, h); x += w; row = max(row, h)
    return im, at
def icon(k):
    """The car from the side as a flat 16x16 picture."""
    bs = ALL[k]; z0 = min(b[0][2] for b in bs); z1 = max(b[1][2] for b in bs); S = 4; s = 15.5 * S / (z1 - z0); im = Image.new("RGBA", (16 * S, 16 * S))
    from PIL import ImageDraw; d = ImageDraw.Draw(im)
    for a, b, m in sorted(bs, key=lambda q: q[1][0]):
        if b[0] < 0 and m != "steel" or m == "glass" or a[0] > 30: continue
        x0, y0 = round((a[2] - z0) * s), round(14 * S - b[1] * s); d.rectangle((x0, y0, max(x0, round((b[2] - z0) * s) - 1), max(y0, round(14 * S - a[1] * s) - 1)), COL[m] + (255,))
    out = Image.new("RGBA", (16, 16))
    for x in range(16):
        for y in range(16):
            p = [q for q in im.crop((x * S, y * S, x * S + S, y * S + S)).getdata() if q[3]]
            if len(p) >= 6: c = max(set(p), key=p.count); out.putpixel((x, y), c)
    return out

SPIN = 8                                                      # pictures in one turn of the blades
def spinning(two=False):
    """Blades going round, one picture below the other. two = one blade through the middle, as on a propeller"""
    N = 64; im = Image.new("RGBA", (N, N * SPIN)); px = im.load(); c = COL["frame"]
    for i in range(SPIN):
        for x in range(N):
            for y in range(N):
                u, v = x + .5 - N / 2, y + .5 - N / 2; d = math.hypot(u, v); a = (math.atan2(v, u) - i / SPIN * (math.pi if two else math.pi / 2) * 3) % (math.pi if two else math.pi / 2)
                if d < N / 2 and (a * d < 4.2 or d < 3): px[x, y + i * N] = tuple(min(255, q + (26 if a * d < 1.4 else 0)) for q in c) + (255,)
                elif N / 2 - 2 < d < N / 2 and (x + y) % 3 == 0: px[x, y + i * N] = (150, 154, 160, 255)
    return im

# ---------------------------------------------------------------- sounds
LOOP = .8                                                     # seconds of the engine loop at normal pitch
def sounds():
    from guns import SR, lp
    r = np.random.default_rng(4); n = int(SR * LOOP); t = np.arange(n) / SR
    x = sum(np.sin(2 * np.pi * f * t + f) / (i + 1) ** .6 for i, f in enumerate((45, 90, 135, 180, 270, 360))) * (1 + .5 * np.sign(np.sin(2 * np.pi * 22.5 * t))) + lp(r.normal(size=n), 700) * 3
    engine = np.tanh(x * .7) * np.minimum(1, t / .08) * np.minimum(1, (LOOP - t) / .08)
    n = int(SR * .8); t = np.arange(n) / SR; noise = r.normal(size=n)
    crash = noise * np.exp(-t * 9) + sum(np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, d in ((410, 7), (733, 9), (1190, 12), (2210, 16))) * .5 + np.sin(2 * np.pi * 70 * t) * np.exp(-t * 14) * 1.6
    n = int(SR * .35); t = np.arange(n) / SR; ram = np.sin(2 * np.pi * (95 - 90 * t) * t) * np.exp(-t * 15) * 1.5 + lp(r.normal(size=n), 900) * np.exp(-t * 20) * 4
    n = int(SR * LOOP); t = np.arange(n) / SR; edge = np.minimum(1, t / .05) * np.minimum(1, (LOOP - t) / .05)
    beat = np.exp(-((t * 12.5) % 1) * 5.5); heli = np.tanh((lp(r.normal(size=n), 420) * 9 * beat + np.sin(2 * np.pi * 50 * t) * beat * 1.1 + lp(r.normal(size=n), 2500) * .25) * .9) * edge
    prop = np.tanh((sum(np.sin(2 * np.pi * f * t + f) / (i + 1) ** .5 for i, f in enumerate((75, 150, 225, 300, 450, 600))) * (1 + .35 * np.sin(2 * np.pi * 37.5 * t)) + lp(r.normal(size=n), 1800) * 1.6) * .7) * edge
    n = int(SR * LOOP); t = np.arange(n) / SR; whine = (np.sin(2 * np.pi * 95 * t) * .5 + np.sin(2 * np.pi * 191 * t) * .3 + np.sin(2 * np.pi * 285 * t + np.sin(2 * np.pi * 5 * t)) * .15 + lp(np.random.default_rng(7).normal(size=n), 900) * .5) * edge
    n = int(SR * 1.8); t = np.arange(n) / SR; boom = np.tanh((lp(r.normal(size=n), 500) * 14 * np.exp(-t * 3) + r.normal(size=n) * np.exp(-t * 16) * 1.4 + np.sin(2 * np.pi * (60 - 14 * t) * t) * np.exp(-t * 3.4) * 1.5))
    return {k: v / np.abs(v).max() * a for k, v, a in (("heli", heli, .75), ("prop", prop, .55), ("boom", boom, .95), ("engine", engine, .6), ("whine", whine, .4), ("crash", crash, .85), ("ram", ram, .85))}
def view(k, turn=35, tilt=22, s=5, spin=False, more=False):
    """The vehicle as a picture, seen from the side it is turned to."""
    sets = [(ALL[k], *paint(k))] + ([(MORE[k], *paint(k, MORE[k]))] if more else []); W = 900; H = 640; buf = np.full((H, W), 1e9); out = np.zeros((H, W, 4), np.uint8); out[:] = (196, 184, 160, 255); c, q = math.cos(math.radians(turn)), math.sin(math.radians(turn)); ct, st = math.cos(math.radians(tilt)), math.sin(math.radians(tilt)); N = max(2, int(s * 1.7))
    for a, b, uv, tx in [(q[0], q[1], uv, np.asarray(im)) for boxes, im, at in sets for q, uv in zip(boxes, at)]:
        for f, (u, v, w, h) in uv.items():
            i, j = np.meshgrid((np.arange(w * N) + .5) / (w * N), (np.arange(h * N) + .5) / (h * N)); X, Y, Z = [np.array(0.) + a[n] for n in range(3)]; d = [b[n] - a[n] for n in range(3)]
            if f in ("north", "south"): x = b[0] - i * d[0] if f == "north" else a[0] + i * d[0]; y = b[1] - j * d[1]; z = np.full_like(i, a[2] if f == "north" else b[2])
            elif f in ("east", "west"): z = b[2] - i * d[2] if f == "east" else a[2] + i * d[2]; y = b[1] - j * d[1]; x = np.full_like(i, b[0] if f == "east" else a[0])
            else: x = a[0] + i * d[0]; z = a[2] + j * d[2] if f == "up" else b[2] - j * d[2]; y = np.full_like(i, b[1] if f == "up" else a[1])
            px = x * c + z * q; pz = z * c - x * q; sx = (W / 2 + px * s).astype(int); sy = (H * .72 - (y * ct - pz * -st) * s).astype(int); dep = pz * ct - y * st
            col = tx[(v + (j * h).astype(int)).clip(0, tx.shape[0] - 1), (u + (i * w).astype(int)).clip(0, tx.shape[1] - 1)]; ok = (col[..., 3] > 0) & (sx >= 0) & (sx < W) & (sy >= 0) & (sy < H)
            o = np.argsort(-dep[ok]); sx, sy, dd, col = sx[ok][o], sy[ok][o], dep[ok][o], col[ok][o]; g = dd < buf[sy, sx]; buf[sy[g], sx[g]] = dd[g]; out[sy[g], sx[g]] = col[g]
    return Image.fromarray(out)
if __name__ == "__main__":                                    # quick look at the vehicles: python cars.py out.png [names]
    import sys; ks = sys.argv[2:] or list(CARS); s = Image.new("RGBA", (900 * 2, 640 * len(ks)))
    for i, k in enumerate(ks):
        z = 640 / (max(max(b[1][2] for b in ALL[k]) - min(b[0][2] for b in ALL[k]), (max(b[1][0] for b in ALL[k]) - min(b[0][0] for b in ALL[k])) * .8) * 1.45)
        for j, t in enumerate((35, 215)): s.paste(view(k, t, 22, z), (900 * j, 640 * i))
        s.paste(icon(k).resize((96, 96), Image.NEAREST), (10, 640 * i + 10), icon(k).resize((96, 96), Image.NEAREST))
    s.resize((s.width // 2, s.height // 2)).save(sys.argv[1])
