"""Gadgets: things you steer from far away (RC car bomb, drone), security cameras and zip lines. Numbers, shapes and texts for both editions."""
RANGE = 64                # blocks between you and what you steer. Cameras too
NEAR = 3                  # a zombie this close to your body wakes you up
CHARGE = dict(range=5, step=dict(rc_car=1, drone=2))      # seconds of battery a Charging Station gives back every second, while you carry the gadget this close to it
TURN = dict(most=5, ramp=2)          # degrees a tick at most. Every so many ticks of holding the key it turns one degree faster, so a short tap only turns a little
CAR = dict(battery=60, step=.04, fast=10, back=4, eye=.45, look=8)                       # battery in seconds. Speed goes up one step a tick
DRONE = dict(battery=90, step=.05, fast=9, back=5, climb=.25, look=25, drop=20)          # drop: ticks between two grenades
BLAST = dict(radius=5.5, near=60, far=36, self=12, heard=64)                             # what the car does when it goes off
WATCH = 25                # ticks you still see the explosion
CAM = dict(swing=40, time=160, look=15)       # how far a camera swings to each side, and ticks from one side to the other
ZIP = dict(reach=48, sag=.01, start=4, fast=16, step=.05, hang=1.6)                      # speed in steps of so many blocks a tick, one step every other tick. hang: how far below the line you sit

GADGETS = {
    "rc_car": ("RC Car Bomb", "Use it to drive it away. Jump: boom. Charge it at a Charging Station", CAR["battery"]),
    "drone":  ("Drone", "Use it to fly it. It drops your grenades. Charge it at a Charging Station", DRONE["battery"]),
}
ITEMS = {**{k: (n, "music_disc_5", 1, tip) for k, (n, tip, _) in GADGETS.items()}, "zip_line": ("Zip Line", "music_disc_5", 16, f"Tap two Power Poles, up to {ZIP['reach']} blocks apart. Ride it with an empty hand")}

# shapes in pixels: (from, to, texture). Front is low z, like the guns
RC_CAR = [((4, 1.5, 2), (12, 4, 14), "red"), ((5, 4, 7), (11, 6.5, 12), "red"), ((5.5, 4.2, 6.4), (10.5, 6, 7), "shiny"), ((5, 4, 2.5), (11, 5.5, 6), "dark"), ((6, 5.5, 3), (7.4, 6.4, 5.5), "red"), ((8.6, 5.5, 3), (10, 6.4, 5.5), "red"), ((11, 6.5, 11), (11.4, 13, 11.4), "shiny")] \
       + [((x, 0, z), (x + 2, 3, z + 3), "dark") for x in (2.4, 11.6) for z in (3, 10)]
DRONE_SHAPE = [((5.5, 6, 5), (10.5, 9, 11), "dark"), ((6.5, 4.5, 4.4), (9.5, 7, 6), "shiny"), ((7.2, 5, 4), (8.8, 6.4, 4.4), "red")] + [((a, 7, 7.4), (a + 4, 8, 8.6), "shiny") for a in (1.5, 10.5)] \
       + [((x, 8, z), (x + 5, 8.6, z + 5), "dark") for x in (0, 11) for z in (1, 10)] + [((x + 2, 6, z + 2), (x + 3, 9, z + 3), "shiny") for x in (0, 11) for z in (1, 10)] + [((x, 7, 3), (x + 1, 8, 13), "shiny") for x in (2, 13)]
KIT = {"rc_car": 1, "drone": 1, "grenade": 8, "zip_line": 4, "pole": 16, "camera": 4, "monitor": 1, "cable": 16, "generator": 1, "fuel_can": 2, "charger": 1}
