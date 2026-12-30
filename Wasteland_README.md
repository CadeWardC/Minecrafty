# Wasteland for Minecraft

**[Read the wiki](https://cadewardc.github.io/Minecrafty/wiki/)**: every item, gun, zombie and vehicle with pictures.

Co-op survival in a ruined world, built one module at a time.

| Folder | For | Version |
|---|---|---|
| `Wasteland_Datapack` + `Wasteland_ResourcePack` | Java Edition, both are needed | 26.2 to 26.4.1 |
| `Wasteland_Addon` | Bedrock Edition | 1.26.70 and newer |
| `tools/wasteland` | Scripts that build both. Not needed to play | |

## Modules

- [x] **1. Steel, fuel and gun bench**
- [x] **2. Guns, scopes and sounds**
- [x] **3. Special infected, base damage, hordes, barricades, traps, turrets**
- [x] **4. Cars with seats, trunks, fuel and ramming**
- [x] **5. Skills, and what dying costs**
- [x] **6. Wasteland world, ruins, oil rigs, loot in barrels**
- [x] **7. More cars, planes and helicopters, bigger and more varied cities**
- [x] **8. Enemy helicopters that hunt you and can be shot down, air drops guarded by hostile survivors, rare safe zones with traders**
- [x] **9. Electricity: cables, generators, solar panels, lamps, electric fences**
- [x] **10. Machines that work, and car upgrades**
- [x] **11. Electric bike and car, charging station, gas pumps**
- [x] **12. Refinery and chemistry, special ammo, bombs, armor, gun accessories, riot zombies and sleepwalkers**
- [x] **13. Six benches, city themes with subways, titanium, radiation, a reactor and locked bunkers**
- [x] **14. Gadgets: RC car bomb, drone, zip lines, security cameras, nine more gun accessories**
- [x] **15. Bandit camps, human souls and bosses, zombie towers, Roper, Drill Rig, belts and elevators, Gunsmithing Wall**
- [x] **16. Sorters and chest unloaders, guns built in front of your eyes, turrets that need power**

**Start a new world.** The wasteland replaces the whole Overworld. In a world you already have, new areas would turn into wasteland right next to the old land, so keep the pack out of worlds you want to keep.

## Install: Java

1. Copy `Wasteland_ResourcePack` into `.minecraft/resourcepacks`, then turn it on under Options > Resource Packs. Every player needs it.
2. Choose **Create New World**, turn cheats on, and open the **More** tab > **Data Packs**. Drag `Wasteland_Datapack` onto that screen, move it to the right side and press Done.
3. Leave the world type on Default and create the world. If Minecraft warns about experimental settings, go ahead (the pack brings its own world and bullet damage).
   A gold "Wasteland" message in chat means it works.

To try everything at once, run `/function wl:kit`, `/function wl:kit_guns`, `/function wl:kit_defense`, `/function wl:kit_power`, `/function wl:kit_cars`, `/function wl:kit_upgrades`, `/function wl:kit_air`, `/function wl:kit_oil`, `/function wl:kit_nuke`, `/function wl:kit_gadgets`, `/function wl:kit_souls` and `/function wl:kit_skills`.
For zombies: `/function wl:spawn/tank` (or `runner`, `spitter`, `bomber`, `screamer`, `riot`, `sleeper`, `roper`, `walker`, the bandits `bandit`, `swordsman`, `warlord`, the bosses `butcher`, `brood`, `jugger`, `storm`, `overlord`) and `/function wl:horde/start`.

## Install: Bedrock

1. Double-click `Wasteland_Addon/Wasteland.mcaddon`.
2. Create a **new** world with cheats on and turn on **Wasteland (Behavior)** under Behavior Packs. The resource pack comes with it.

To try everything at once, run `/wl:kit`, `/wl:kit_guns`, `/wl:kit_defense`, `/wl:kit_power`, `/wl:kit_cars`, `/wl:kit_upgrades`, `/wl:kit_air`, `/wl:kit_oil`, `/wl:kit_nuke`, `/wl:kit_gadgets`, `/wl:kit_souls` and `/wl:kit_skills`.
For zombies: `/summon wl:tank` (or any of the names above) and `/wl:horde`.

## Put it on a server

| Server | Unzip this into the server's folder |
|---|---|
| Java | [`Wasteland_Java_Server.zip`](docs/download/Wasteland_Java_Server.zip) |
| Bedrock Dedicated Server | [`Wasteland_Bedrock_Server.zip`](docs/download/Wasteland_Bedrock_Server.zip) |

Each zip has a text file with the few lines to set in `server.properties`. Both need a new world.
For a Realm or a rented Bedrock server, create the world with the add-on on your own device and upload it.
After changing a pack, run `python tools/server_zips.py` to make the zips again.

## Module 1: how it works

**Steel**, either way:
- Raw iron or an iron ingot + coal or charcoal = Steel Blend. Smelt it.
- 4 Scrap Metal = Scrap Bundle. Smelt it. A blast furnace is twice as fast.

**Scrap** drops from zombies and husks you kill, or put a bucket, minecart, iron door or rails in the Workbench.

**Meat:** smelt Rotten Flesh into Meat Scraps, in a furnace or twice as fast in a smoker. 9 Meat Scraps make a Raw Porkchop.

**Fuel**, either way:
- Smelt a Can of Crude Oil, or put it in a Refinery for plastic too. Rebuild the Oil Pump at an oil rig to get it.
- 8 coal + Empty Fuel Can in a Refinery.

**Empty Fuel Can**: 6 steel makes 2 (`_S_` / `S_S` / `SSS`).

**Workbench:** 3 Scrap Metal, 4 planks, 1 crafting table (`SSS` / `PCP` / `P_P`), in a crafting table. It is a crafting table itself, for gun and vehicle parts, ammo, armor, defenses, scopes, salvage and the five other benches. Lay the materials out in the grid. Its recipe book shows every pattern, and so does the [wiki](https://cadewardc.github.io/Minecrafty/wiki/stations.html).

| Bench | Cost | What it makes |
|---|---|---|
| Gunsmithing Wall | 3 Steel Ingot, 3 Scrap Metal, 2 Stick | Guns |
| Attachment Bench | 2 Steel Ingot, 1 Optic Lens, 5 Stick | Puts scopes and accessories on your gun |
| Garage Bench | 5 Steel Ingot, 3 Scrap Metal | Cars, bikes and car upgrades |
| Electrical Bench | 4 Copper Ingot, 1 Redstone, 3 Steel Ingot | Cables, lights, generators and machines |
| Aircraft Bench | 5 Steel Ingot, 1 Circuit Board, 2 Scrap Metal | Planes and helicopters |

**The Gunsmithing Wall** replaces the Gunsmithing Bench. Hold it and right-click a wall 4 blocks wide and 2 high, with free space in front. Every gun part has its own frame, like an item frame:
1. Tap a frame with a part to put it in. Tap it with an empty hand to take it out.
2. Or tap the last frame, the one with the red book, and pick a gun: the parts you have go in by themselves.
3. When the last part is in, you build the gun: two gloved hands take one part after the other out of its frame and push it on, until the gun is done and yours. That takes 5 to 7 seconds. Walk off and the parts stay in the frames.
4. A Pistol, Pump Shotgun or Assault Rifle could still become a bigger gun with more parts. If you put the parts in by hand, those three wait until you tap the gun.
5. Take the wall down with sneak and punch (Java) or by mining it (Bedrock). It comes down by itself if the wall behind it breaks. All that was in it drops.

An old Gunsmithing Bench in your bag goes on a wall the same way. One that stands in your world comes off when you open or mine it: you get the wall and everything that was in it. The first walls, 5 wide and 3 high, come down by themselves with everything in them.

All five are made at the Workbench. The other four have a slot for every part, with a faint picture of what goes in:
1. Put the parts in. When they fit, the finished thing shows up on the right.
2. Take it. That uses the parts.
3. Tap the red book for a list. Pick something, and the parts you have go in by themselves.
4. A red sign means something is missing. Its text says what.

Mine a bench to pick it up. What was in it drops too. Benches from before 0.9 change by themselves, on Bedrock when you tap them.

## Module 2: how it works

| | Java | Bedrock |
|---|---|---|
| Fire | Left-click | Hit |
| Aim | Right-click, once more to stop | Use, once more to stop |
| Reload | F (swap hands), or fire an empty gun | Sneak twice quickly, or fire an empty gun |
| Auto, burst or single (SMG, Assault Rifle, LMG) | Sneak, then left-click and right-click at the same time | Sneak, then Hit and Use at the same time |

Make gun parts, ammo, scopes and accessories at the Workbench, and put guns together at the Gunsmithing Wall. Guns come empty. To put a scope or accessory on, open the Attachment Bench, put the gun in the middle and the part next to it. Take the part out to get it off.

| Gun | Damage | Magazine | Fire | Range | Ammo | Scopes |
|---|---|---|---|---|---|---|
| Pistol | 6 | 15 | click | 24 | Pistol | Red Dot |
| Magnum | 16 | 8 | click | 36 | Magnum | Red Dot, Rifle |
| SMG | 4 | 50 | hold | 18 | Pistol | Red Dot |
| Pump Shotgun | 4 x8 | 8 | click | 10 | Shells | Red Dot |
| Auto Shotgun | 3 x8 | 10 | click | 9 | Shells | Red Dot |
| Assault Rifle | 7 | 40 | hold | 40 | Rifle | Red Dot, Rifle |
| Hunting Rifle | 24 | 15 | click | 80 | Rifle | Red Dot, Rifle, Sniper |
| LMG | 6 | 100 | hold | 36 | Rifle | Red Dot, Rifle |

A zombie has 20 health. Headshots do double damage. Past its range a bullet does half, and it stops at twice the range.
Bullets don't hurt other players.

| Scope | Spread | Recoil | Range | Zoom |
|---|---|---|---|---|
| Red Dot Sight | x0.6 | x0.85 | x1.2 | 1.3x |
| Rifle Scope | x0.35 | x0.75 | x1.6 | 2x |
| Sniper Scope | x0.1 | x0.7 | x2.0 | 10x on Java, 8x on Bedrock |

- **Java sniper scope:** hold right-click to look through it, let go to fire.
- **Slow aim (Bedrock):** `/wl:slow_aim` makes your view turn 33% slower while you aim, again makes it 50%, once more turns it off. No add-on can change the sensitivity itself, so this holds your view still for one tick out of every three or two. It can look a little choppy. It works without cheats and is off until you turn it on.
- **Slow aim (Java):** `/trigger wl.slow_aim` makes your view turn 40% slower while you aim. The same again turns it off. A pack can’t change the mouse sensitivity itself, so this turns the view back a little 20 times a second, and that can look shaky. It is off until you turn it on. The two strongest scopes are slower without it.
- **Java zoom** needs *FOV Effects* at 100% (Options > Accessibility). Aiming also slows you down, because that is how the zoom works.
- **Bedrock:** guns show as flat items in the hand and scopes zoom without a scope circle. Recoil is a camera shake.

**Accessories:** one at the muzzle, one under the barrel, one magazine, one at the trigger. Made at the Workbench, put on at the Attachment Bench.

| Accessory | Made from | What it does |
|---|---|---|
| Silencer | 3 Steel Ingot, 2 Plastic | Zombies hear you from a fifth of the way. 10% less damage. Pistol, SMG and both rifles |
| Extended Mag | 1 Magazine, 1 Steel Ingot, 2 Plastic | Half as many shots again |
| Flashlight | 1 Optic Lens, 1 Glass, 2 Copper Wire, 1 Plastic | Lights up 20 blocks. Wakes Sleepwalkers |
| Laser | 2 Optic Lens, 1 Circuit Board, 2 Copper Wire, 1 Plastic | Twice as accurate from the hip |
| Grenade Launcher | 4 Steel Ingot, 2 Gun Barrel, 2 Plastic, 1 Trigger Group | Fires Grenades, one every 5 seconds. Assault Rifle and LMG |
| Choke | 1 Gun Barrel, 2 Steel Ingot | Tighter spread, hits farther |
| Long Barrel | 2 Gun Barrel, 2 Steel Ingot | Reaches 40% farther. Takes half a second to aim |
| Bayonet | 4 Steel Ingot, 1 Stick | Punch to stab, even with an empty gun |
| Foregrip | 1 Steel Ingot, 2 Plastic | Half the recoil |
| Bipod | 4 Steel Ingot, 1 Plastic | Sneak for almost no recoil |
| Quick Mag | 1 Magazine, 2 Plastic, 1 Rubber | Reloads 40% faster |
| Shell Holder | 2 Leather, 2 Scrap Metal | Loads shells twice as fast |
| Rapid Trigger | 2 Trigger Group, 1 Steel Ingot | Shoots faster, kicks harder |
| Lucky Charm | 3 Copper Ingot, 2 Copper Wire | Now and then a kill leaves a bit more scrap |

To switch the flashlight or fire the launcher, sneak + F on Java, sneak + Use on Bedrock.
**Noise:** a shot brings up to 3 zombies that hear it, from 24 blocks for a pistol up to 44 for the Hunting Rifle.
**Special ammo** fits every gun. Put it in your hotbar and reload: it goes in first, and your old rounds come back. Fire burns for 5 seconds, shock stuns for 4, piercing goes through 2 more bodies and riot shields and does 50% more to Tanks and Riot Zombies.

## Module 3: how it works

Zombies no longer burn in daylight. By day one or two at a time wander by, never more than about four near you; nights are much busier. Every new zombie has a chance to be a special one:

| Zombie | Chance | Health | What it does |
|---|---|---|---|
| Walker | 58.5% | 20 | The usual one |
| Runner | 14% | 14 | Fast, but weak |
| Spitter | 6% | 18 | Spits acid that leaves a burning puddle for 6 seconds |
| Bomber | 5% | 12 | Hisses for a second next to you or your wall, then blows a hole. Shot from afar it only hurts what is close, other zombies too |
| Screamer | 3.5% | 16 | Screams for 2.5 seconds, then 6 more zombies come. Kill it first |
| Riot Zombie | 3.5% | 34 | Its shield stops bullets from the front. Get behind it, blow it up, or use shock or piercing rounds |
| Roper | 3.5% | 30 | Throws a rope from up to 16 blocks away and slowly pulls you in. You can still shoot. Kill it, or get something solid between you |
| Sleepwalker | 4.5% | 26 | Leaves you alone until you hit it or shine a light on it. Then it runs. Never in hordes |
| Tank | 1.5% | 200 | Throws rocks and smashes walls 8 times as fast |

**Water** doesn't stop them: they swim after you and dive, a little slower than you swim.

**Hordes:** every 10 to 20 minutes, 10 to 18 zombies gather 40 blocks (Bedrock: about 32) from a random player and attack. You hear them first. Not on Peaceful. With more than 4 players online there is one horde for every 4, in different places. Every friend within 96 blocks of you brings 5 more.

**Nights:** from sunset to sunrise (about 8 minutes) zombies are 20% faster and notice you from 48 blocks, not 28. About half are special kinds instead of 42%, hordes are 40% bigger, and kills give double Scavenging XP. Chat warns you when the sun goes down. The numbers are `NIGHT` and `HORDE` in `tools/wasteland/undead.py`.

To keep servers fast, hordes and screamers add no zombies once there are 50 around a player or 150 in the world.

**Base damage:** zombies break blocks only when they are after a player and stuck. They dig through walls, up at towers and down into bunkers. They keep at it for about 45 seconds after losing sight of you, 90 in a horde.
- Leaves, wool and glass take 4 hits, wood and dirt 12, stone 24, metal and deepslate 48. One zombie hits twice a second, and several add up.
- Nothing breaks obsidian. To turn block damage off, set the game rule for mob griefing to false.

Build defenses at the Workbench:

| Defense | Cost | What it does |
|---|---|---|
| Wooden Barricade x2 | 7 Stick, 2 Scrap Metal | 60 zombie hits |
| Steel Barricade x2 | 3 Steel Ingot, 2 Scrap Metal | 240 zombie hits |
| Spike Trap x2 | 1 Steel Ingot, 4 Scrap Metal | 4 damage every half second, about 120 uses |
| Barbed Wire x3 | 1 Steel Ingot, 2 Scrap Metal | Slows zombies a lot and does 1 damage a second. Zombies, their blasts included, can't break it or the block it lies on |
| Land Mine x2 | 1 Steel Ingot, 4 Gunpowder, 1 Redstone | 30 damage to everything within 3.5 blocks, once. Blocks are safe |
| Auto Turret x1 | 1 Gun Barrel, 1 Gun Receiver, 4 Steel Ingot, 2 Redstone, 1 Trigger Group | 6 damage, 4 shots a second, 24 blocks. **Needs 20 W** and Pistol Ammo |

- **Pick up:** just mine it. On Bedrock, sneak and punch the turret.
- **Repair** barricades and turrets with a Repair Kit. Java: look at it and hold right-click for a second (sneak for the turret). Bedrock: right-click it.
- **Turrets only work with power.** Run a Power Cable from a generator, solar panel or battery to it. No cable, a switch that is off, an empty tank or a battery at 0%: it hangs its guns and does not shoot. Its name says so. Turrets that ran without a cable before need one now.
- **Load the turret:** open it like a chest and put Pistol Ammo in. A hopper works too.
- Traps and turrets don't hurt players, but stand back from a mine when it goes off. Turret kills don't count as yours, so on Java they give no scrap.

## Electricity: how it works

Build it at the Electrical Bench. It works in a world you already have: nothing in this table needs new land.

| Machine | Cost | What it does |
|---|---|---|
| Power Cable x2 | 3 Copper Wire, 1 Rubber | Joins two machines, up to 16 blocks |
| Copper Wire x8 | 2 Copper Ingot | For everything here |
| Circuit Board x1 | 1 Silicon, 3 Copper Wire, 1 Redstone | For solar panels and spotlights |
| Fuel Generator x1 | 1 Engine, 6 Steel Ingot, 6 Copper Wire, 2 Rubber | Makes 100 W. One Fuel Can runs 10 minutes, the tank holds 4. Zombies within 32 blocks hear it |
| Solar Panel x1 | 4 Silicon, 3 Glass, 1 Circuit Board, 2 Steel Ingot | Makes 20 W by day, under open sky |
| Battery Bank x1 | 2 Car Battery, 3 Battery Acid, 4 Copper Wire, 4 Steel Ingot | Charges with what is left over. Holds 20 W for 10 minutes |
| Power Pole x4 | 8 Stick, 1 Steel Ingot, 2 Copper Wire | Carries cables. Tap a pole with a pole to stack it |
| Power Switch x1 | 1 Steel Ingot, 2 Copper Wire, 1 Redstone | Tap it to cut the power behind it |
| Lamp x2 | 2 Glass, 2 Copper Wire, 1 Steel Ingot | Light level 15. Uses 5 W |
| Spotlight x1 | 1 Optic Lens, 1 Circuit Board, 2 Glass, 3 Steel Ingot | Slows zombies up to 15 blocks in front of it. Uses 15 W |
| Electric Fence x2 | 2 Steel Ingot, 4 Copper Wire, 1 Rubber | 3 damage a second and stuns. Uses 2 W. Pieces that touch share power |
| Zombie Treadmill x1 | 5 Steel Ingot, 4 Rubber, 2 Wheel, 1 Electric Motor | Makes 40 W while a zombie is caught on it. One zombie lasts 10 minutes. Not for tanks. Turrets and fences leave the runner alone |
| Fuse Box x1 | 3 Steel Ingot, 1 Circuit Board, 4 Copper Wire | When there is not enough power it picks what stays on. Tap it to choose what comes first: defenses, lamps or machines |
| Electric Gate x3 | 4 Steel Ingot, 1 Circuit Board, 1 Electric Motor | Opens for people within 5 blocks, 14 in a car. Pieces that touch move together. 1 W each. Tap it to open it without power |
| Alarm x1 | 2 Steel Ingot, 1 Circuit Board, 1 Car Battery, 2 Copper Wire, 2 Redstone | Rings 30 seconds before a horde, and when a zombie that is after you is 24 blocks away. Uses 3 W |
| Powered Bench x1 | 8 Steel Ingot, 8 Scrap Metal, 1 Circuit Board, 1 Electric Motor | A Workbench within 8 blocks makes twice as much ammo. Uses 20 W |
| Garage Lift x1 | 10 Steel Ingot, 2 Electric Motor, 1 Circuit Board, 2 Rubber | Repairs vehicles parked within 5 blocks, 3 health a second. Use Fuel Cans on it and it fills the tank too. Uses 15 W |
| Crusher x1 | 12 Steel Ingot, 2 Electric Motor, 1 Circuit Board, 2 Wheel | Tap it with ore or junk, 3 seconds each. Uses 30 W |
| Tripwire x4 | 1 Steel Ingot, 3 Copper Wire | Lets power through when a zombie walks over it. Pieces that touch work as one. You can walk through it |
| Motion Sensor x1 | 2 Steel Ingot, 1 Circuit Board, 1 Optic Lens, 2 Copper Wire, 1 Redstone | Lets power through when a zombie is within 12 blocks |
| Charging Station x1 | 5 Steel Ingot, 1 Circuit Board, 1 Transformer, 2 Rubber | Charges electric cars and bikes within 5 blocks, full in 3 minutes. Uses 30 W |
| Refinery | 12 Steel Ingot, 1 Electric Motor, 1 Transformer, 1 Circuit Board, 2 Glass | Makes fuel out of crude oil or coal. Uses 40 W |
| Chemistry Station | 6 Steel Ingot, 6 Glass, 1 Circuit Board, 1 Transformer | Makes special ammo, bombs and medicine. Uses 25 W |
| Medical Station | 5 Steel Ingot, 1 First Aid Kit, 1 Circuit Board, 1 Transformer | Heals everybody within 4 blocks, half a heart a second. Uses 15 W |
| Electric Motor | 6 Copper Wire, 2 Steel Ingot, 1 Redstone | For everything that moves |
| Transformer | 3 Steel Ingot, 5 Copper Wire, 1 Rubber | For big machines, and to fix a city power station |
| Radio | 3 Steel Ingot, 2 Circuit Board, 1 Car Battery, 4 Copper Wire | Uses 10 W. Once a day it can name a locked bunker and its code |
| Security Camera x2 | 2 Steel Ingot, 1 Optic Lens, 1 Circuit Board, 2 Copper Wire | An eye on your gate. Uses 2 W |
| Security Monitor | 3 Steel Ingot, 2 Glass, 2 Circuit Board | Shows every camera on the same cables. Uses 5 W |
| Reactor | 6 Titanium, 20 Steel Ingot, 3 Transformer, 1 Control Panel, 1 Electric Motor | Makes 500 W. One Fuel Rod runs an hour |

- **Connect:** hold a Power Cable, tap one machine, then the next. Tap the same two again to take the cable down. Cables go through walls.
- **Zombies chew cables** they can reach while they are after somebody. A cable between poles 3 high is safe.
- **Sensors** go between the power and what they switch on: generator, cable, sensor, cable, lamps or fences. Power gets through when a zombie comes, and for 10 seconds after the last one.
- **Crusher:** 1 Raw Iron → 2 Metal Dust, 3 Scrap Metal → 1 Metal Dust, 1 Raw Copper → 8 Copper Wire, 1 Old Tire → 2 Rubber, 1 Bone → 6 Bone Meal, 1 Gravel → 1 Sand. Metal Dust smelts into steel.
- **Refinery:** 1 Can of Crude Oil → 1 Fuel Can and 4 Plastic. 8 coal + 1 Empty Can → 1 Fuel Can. 8 seconds each.
- **Oil Pumps** stand broken at every oil rig and can’t be moved. Tap one with 12 Steel Ingots and an Engine to rebuild it, bring it 40 W, then tap it with an Empty Can. A new can of crude oil comes up every 2 minutes, up to 8. It is loud, so zombies come.
- **Chemistry Station:** tap it for its own menu. It makes everything in the table below, and only while it has power.
- **Gas Pumps** stand at gas stations and can’t be moved. Bring 10 W to one, then tap it with an Empty Can or park within 4 blocks. A new can comes up every 3 minutes, up to 8.
- **Not enough power?** Without a Fuse Box, everything on that network goes dark until there is. Tap any machine to see what is made, needed and stored.
- **Turrets** use 20 W each and do nothing without it. After a battery ran empty, they start again once it has charged for a moment.

| At the Chemistry Station | Made from | |
|---|---|---|
| Fire Rounds x20 | 2 Steel Ingot, 3 Gunpowder, 2 Animal Fat | Sets zombies on fire |
| Shock Rounds x20 | 2 Steel Ingot, 2 Gunpowder, 4 Copper Wire, 1 Battery Acid | Stuns zombies, lowers riot shields |
| Piercing Rounds x20 | 5 Steel Ingot, 4 Gunpowder | Goes through bodies and shields |
| Pipe Bomb x2 | 2 Steel Ingot, 5 Gunpowder, 1 Copper Wire | Throw it. It lands, beeps and pulls zombies in, then goes off: 40 damage, 26 farther out, 4.5 blocks. Blocks are safe |
| Firebomb x2 | 2 Glass, 3 Animal Fat, 1 Paper | Throw it: the ground burns for 8 seconds |
| Grenade x3 | 3 Steel Ingot, 6 Gunpowder, 1 Plastic | For the Grenade Launcher: 60 damage, 30 farther out, 5 blocks |
| First Aid Kit | 3 Bandage, 1 Battery Acid, 1 Plastic | Heals 10 hearts |
| Painkillers x2 | 2 Bone Meal, 1 Redstone, 1 Plastic | 20% less damage for a minute |
| Adrenaline | 1 Battery Acid, 2 Redstone, 1 Plastic | Much faster for 30 seconds |
| Battery Acid x2 | 2 Gunpowder, 1 Copper Ingot, 1 Glass | For battery banks |

**Armor:** Scrap (12 points for a full set) needs scrap and leather. Plastic (17, iron has 15) needs plastic, steel and leather. Titanium (21) is the best. A full Hazard Suit (9) keeps radiation out. All are made at the Workbench. You wear them like any other armor.
- **Materials:** rubber is smelted from Old Tires (garages, farms, oil rigs, the Mechanic). Silicon is smelted from a Silicon Mix (2 sand and 1 coal, by hand). Battery Acid drops from Spitters. Circuit Boards and wire also turn up in offices and garages.
- **Pick up:** Java: sneak and punch. Bedrock: mine it. Whole cans of fuel come back, a charge does not.

The numbers are in `tools/wasteland/power.py`.

## Titanium, radiation and gadgets

- **Titanium:** ore deep underground (iron pickaxe) or panels from plane crashes. Smelt Raw Titanium.
- **Radiation:** ruined reactors are full of it. After 5 seconds it hurts more and more. Four pieces of a Hazard Suit keep it out. Raw uranium burns you while you carry it, Fuel Rods don't.
- **Reactor:** makes 500 W. If it breaks while it runs, everything 16 blocks around is radioactive for 15 minutes.
- **City power station:** fix it with 2 Transformers, 1 Electric Motor and 16 Copper Wire. Street lights and gas pumps up to 100 blocks around work again, and it gives you 300 W.
- **Bank vault:** give the lock 40 W for a moment.
- **Locked bunkers:** the Radio names a place 180 to 420 blocks away, and the code for its keypad.

| Gadget | Cost | What it does |
|---|---|---|
| RC Car Bomb | 2 Steel Ingot, 1 Wheel, 1 Electric Motor, 1 Car Battery, 1 Circuit Board, 8 Gunpowder | Drive it under a horde and set it off. 60 seconds of battery |
| Drone | 6 Plastic, 2 Titanium, 2 Electric Motor, 1 Car Battery, 2 Circuit Board, 1 Optic Lens | Look around, or drop grenades from above. 90 seconds of battery |
| Zip Line | 2 Steel Ingot, 6 Copper Wire, 1 Wheel | Tap one Power Pole, then another up to 48 blocks away. Tap the higher pole with an empty hand and ride down |

| | Java | Bedrock |
|---|---|---|
| Start the car or drone | Right-click with it | Use it |
| Drive or fly, turn | W and S, A and D | The stick, or look around |
| Car: boom | Space | Jump or Use |
| Drone: up, down | Space, Ctrl | Jump, Sneak |
| Drone: drop a grenade | Space and Ctrl together | Use |
| Stop | Sneak | Switch to another slot. Sneak works for the car too |
| Cameras: next, leave | A and D, Sneak | Stick to the side, Sneak |

Your body stays where it is. If a zombie gets close, you wake up. A Charging Station fills gadgets you carry. They reach 64 blocks.

## Bandits, souls, bosses and towers

**Bandit camps** are walled, with four towers, tents, turrets and a big hall. A camp wakes up when you come close. Once 8 of them are left, more come through the gate. When all are dead, two barrels with their stash show up in the hall. After an hour the camp is back.

| Who | Health | Fights with | Has a Human Soul |
|---|---|---|---|
| Bandit | 30 | Assault Rifle | 45% |
| Bandit Swordsman | 50 | Sword. Its plates keep off 45% of the damage | 60% |
| Bandit Warlord | 200 | LMG. Armor keeps off 35% | 100%, 3 to 5 of them |
| Bandit Turret | 80 | Shoots people up to 28 blocks away. Shoot it to pieces | no |

Raiders at supply drops carry a soul now and then too: 15%, heavy ones 40%.

**Soul Altar:** 5 Steel Ingot, 2 Bone Meal, 1 Human Soul, at the Workbench. Place it outside with 6 blocks of air above it, tap it and pick a boss.

| Boss | Souls | Health | What it does | Dead Heart | A gun nobody can build |
|---|---|---|---|---|---|
| The Butcher | 3 | 300 | Throws a hook, pulls you in, then charges | 35% | 20% |
| The Broodmother | 6 | 400 | Never alone. Spits acid three ways | 50% | 35% |
| The Juggernaut | 10 | 600 | Shakes the ground and throws half a house at you | 70% | 50% |
| The Stormcaller | 15 | 500 | Calls lightning down on you, then stands behind you | 85% | 70% |
| The Overlord | 25 | 800 | All of them in one. Bring everybody | 100% | 100% |

- **Every boss makes the next one harder**, no matter who summoned it: 6% more health (up to 30%) and 6% more damage (up to 96%) each time. After 4 and 9 bosses their skin gets tougher. After 2, 5 and 9 they get one, two and three special powers: burning, healing, armored, fast, poisonous or pack leader.
- **What you get:** titanium, steel, special ammo, engines, diamonds and more, and one more thing for every 3 bosses. Everybody close by gets Gunplay XP.
- **Dead Heart:** eat it for 2 more hearts, for good. The first 5 count.

**Zombie towers** have eight floors. The door upstairs opens once everything on a floor is dead, and a barrel shows up. One of the first four bosses waits on the roof. Beat it for two barrels with the best loot. The tower fills up again after two hours.

The numbers are in `tools/wasteland/foes.py`.

## Belts, elevators and sorters

Made at the Electrical Bench. Belts and elevators need no power, the other three do. **One cable is enough:** connect it to any belt, elevator, sorter or unloader, and everything that touches in that line has power. One block up or down counts too.

| | Cost | What it does |
|---|---|---|
| Conveyor Belt x8 | 3 Rubber, 3 Steel Ingot, 1 Electric Motor | Carries players, mobs and items 4 blocks a second, the way you look when you place it. Tap it to turn it, tap it with another one to go on |
| Elevator x8 | 2 Rope, 4 Steel Ingot, 1 Electric Motor | Stand in it to go up, 5 blocks a second. Look down or sneak to go down. Tap it with another one to stack it |
| Sorter x1 | 3 Steel Ingot, 1 Electric Motor, 1 Circuit Board, 2 Copper Wire | Sends up to 3 kinds of items out of the sides you pick. Uses 10 W |
| Advanced Sorter x1 | 1 Sorter, 2 Circuit Board, 1 Optic Lens, 4 Copper Wire | The same for 9 kinds. Uses 20 W |
| Chest Unloader x1 | 3 Steel Ingot, 1 Electric Motor, 2 Copper Wire | Takes a stack a second out of the chest behind it and puts it out in front. Uses 10 W |

**Sorters** stand at the end of a belt, or you throw things on top:
1. Tap a side with an item. That side opens, and this item goes out there. Up to 3 kinds, 9 in an Advanced Sorter, on any of the 4 sides.
2. Tap with an item that is already sorted to take it off.
3. Tap a shut side with an empty hand: everything else goes out there. There is one such side.
4. Tap an open side with an empty hand to shut it. What it sorted is forgotten.
5. An item with nowhere to go jams the belt, and everything behind it waits. So does a full chest, or no power. Make a way for it and it goes on.

- **What can stand at a side:** a belt, a chest, barrel, hopper or shulker box, another sorter, a turret (it only takes its ammo), or nothing: then it drops out.
- **Look at a sorter** to see what each side does.
- **Chest Unloader:** place it against a chest. Things come out of the yellow side. Tap it to turn it. It waits while there is no room.

At the top an elevator pushes you out the way it faces. Items go up. Tap the shaft with an empty hand to send them down. Rope drops from Ropers.

## Car upgrades

Make them at the Garage Bench, hold one and use it on the car. It stays on, even when you pick the car up. They fit every car, but no aircraft. The Drill Rig only takes Armor Plates.

| Upgrade | Cost | What it does |
|---|---|---|
| Spiked Ram | 10 Steel Ingot, 6 Scrap Metal | 60% more ramming damage, a third of the damage and speed loss |
| Armor Plates | 16 Steel Ingot, 2 Rubber | 50% more health |
| Nitro | 4 Steel Ingot, 2 Battery Acid, 6 Gunpowder | Jump, or push forward twice: 40% faster for 3 seconds, then 15 seconds of rest. Burns 3 times the fuel. Fits both bikes too |
| Roof Gun | 6 Steel Ingot, 1 Auto Turret, 1 Circuit Board | Shoots by itself while someone is inside: 8 damage twice a second, 24 blocks. Use Rifle Ammo on the car to load it, up to 256 |

The numbers are in `tools/wasteland/cars.py`.

## Module 4: how it works

Build cars and their parts at the Garage Bench. Place the car like a block, then fill it up. New cars have an empty tank.

| Car | Seats | Top speed | Health | Full speed hit | Tank | Trunk | Cost |
|---|---|---|---|---|---|---|---|
| Dirt Bike | 2 | 83 km/h | 80 | 13 | 1 cans, 2000 blocks each | none | 1 Engine, 2 Wheel, 1 Car Battery, 3 Steel Ingot |
| Scrap Buggy | 2 | 68 km/h | 150 | 22 | 2 cans, 1200 blocks each | 27 slots | 1 Chassis, 1 Engine, 4 Wheel, 1 Car Battery, 4 Steel Ingot |
| Muscle Car | 4 | 79 km/h | 220 | 37 | 3 cans, 900 blocks each | 27 slots | 1 Chassis, 1 V8 Engine, 1 Gearbox, 1 Suspension, 4 Wheel, 1 Car Battery, 4 Steel Ingot |
| Pickup Truck | 4 | 54 km/h | 350 | 36 | 4 cans, 800 blocks each | 54 slots | 2 Chassis, 2 Engine, 1 Gearbox, 1 Suspension, 4 Wheel, 1 Car Battery, 8 Steel Ingot, 4 Scrap Metal |
| Camper Van | 4 | 50 km/h | 300 | 30 | 4 cans, 850 blocks each | 108 slots (Bedrock 54) | 2 Chassis, 1 Engine, 1 Gearbox, 1 Suspension, 4 Wheel, 1 Car Battery, 12 Steel Ingot, 4 Glass |
| Armored Truck | 6 | 42 km/h | 700 | 52 | 5 cans, 500 blocks each | 54 slots | 3 Chassis, 2 V8 Engine, 2 Gearbox, 2 Suspension, 6 Wheel, 2 Car Battery, 12 Steel Ingot, 1 Armor Plates |
| Drill Rig | 2 | 26 km/h | 200 | 11 | 2 cans, 900 blocks each | 27 slots | 1 Chassis, 1 Engine, 1 Gearbox, 4 Wheel, 1 Car Battery, 14 Steel Ingot, 3 Titanium |

**Drill Rig:** drive it into rock and it leaves a tunnel 3 wide and 3 high. Look up or down while you drive to dig that way. What it digs goes to the driver, then into the trunk, then onto the ground. The drill wears out: 1 health for every 6 blocks of rock. At 0 it stops until you repair it. It only digs rock, ore and earth, not what you built.

### Electric ones

| Car | Seats | Top speed | Health | Full charge | Trunk | Repair |
|---|---|---|---|---|---|---|
| Electric Dirt Bike | 2 | 76 km/h | 80 | 900 blocks | none | 1 Car Battery, 4 Copper Wire, 1 Circuit Board |
| Electric Car | 4 | 68 km/h | 220 | 1500 blocks | 27 slots | 2 Car Battery, 12 Copper Wire, 3 Circuit Board |

You can’t build these. They are rare, broken finds in areas nobody has been in yet: the bike in city garages and gas stations, the car in the parking decks and malls of big cities. Tap one with everything on you to repair it. Zombies only notice you from half as far. Charge it at a Charging Station. Stranded? A Car Battery puts 25% back in.

| | Java | Bedrock |
|---|---|---|
| Get in | Right-click. The first one in drives | the same |
| Drive | W and S | the same |
| Steer | Look where you want to go, or use A and D | Look where you want to go, or push the stick to the side |
| Brake | S. Let go of everything and it rolls to a stop | the same |
| Get out | Sneak | Sneak |
| Open the trunk | Right-click the back of the car. Bigger ones have two or four | Sneak and right-click |
| Fuel | Right-click with a Fuel Can. You get the empty can back | the same, or punch with it |
| Repair | Right-click with a Repair Kit (+100), Steel Ingot (+40) or Scrap Metal (+10) | the same, or punch with it |
| Pick up | Sneak and punch, with nobody in it and an empty trunk. It keeps its fuel and damage | the same |

- **Ramming** starts at about 14 km/h: the faster, the harder. A walker dies at close to full speed in the buggy, at half speed in the truck, and is only knocked over by the bike. Each hit costs the car a little health and speed. A Tank costs a lot of both.
- **Damage:** crashes, zombies pulling at a car with people in it, Bombers, and 1 health for every 100 blocks. Below a quarter it smokes and slows down. At 0 it breaks down and stays there until you fix it. The trunk is safe.
- **Protection:** people inside take 40% less damage.
- **Driving:** cars pull away gently and turn in a curve, wider the faster they go. In a sharp turn they slow down by themselves. Bumps below about 32 km/h do no damage.
- **Terrain:** cars climb one block and are very slow in water.
- **Shooting:** everyone inside can shoot. Sneaking to aim makes you get out, so fire from the hip.
- **Java:** if someone stands next to the car, a click from inside may hit the car instead of firing.

## Module 5: how it works

Everyone can do everything, and you get better at what you do. There are nine skills, from level 0 to 50. Each level adds the same small bonus.

| Skill | How to earn XP | At level 50 |
|---|---|---|
| **Gunplay** | Shoot zombies and other monsters | Bullets do 25% more damage; 50% less spread and recoil; 30% faster reloading |
| **Melee** | Hit zombies and other monsters without a gun | Hits do 50% more damage and push much harder |
| **Stealth** | Sneak past zombies that have not noticed you, surprise them | Zombies have to be 50% closer to notice you; 50% more damage to those that have not |
| **Medic** | Heal yourself and friends | Bandages and kits heal 50% more; friends within 6 blocks are healed 50% as much; 25% chance to keep the item |
| **Scavenging** | Search containers, kill zombies, take things apart at the Workbench | 50% chance of extra scrap from a kill; 15% chance of ammo from a kill; 50% chance to salvage twice as much |
| **Digging** | Dig stone, dirt, sand and ores | Dig 40% faster; 25% chance to get more out of an ore (not with silk touch); 5% chance to dig up scrap |
| **Building** | Make defenses, repair barricades and turrets | 25% chance to make twice as many defenses; 50% chance to keep the Repair Kit |
| **Driving** | Drive, fly, run over zombies | 40% less fuel used; 50% less crash damage; 10% higher top speed |
| **Mechanics** | Make guns, ammo, parts and cars, repair cars | Car repairs do 50% more; 25% chance to keep the materials |

| | Java | Bedrock |
|---|---|---|
| See your skills | `/trigger wl.skills`, or click **[Skills]** in chat | `/wl:skills` |
| Test with every skill at level 50 | `/function wl:kit_skills` | `/wl:kit_skills` |

- **What you see:** the skill you are using shows its level, progress and new XP above the hotbar, or behind the dashboard. With a gun in your hand, only the new XP shows, above the ammo next to the hotbar. Level-ups show in chat.
- **XP needed:** 50 for the first level, then 10 more for each level after that. Level 50 takes 14,750 XP.
- **XP earned:** 1 per point of health your bullets or hits take off a monster, 3 per point you heal, 5 for surprising a zombie, 4 for every 2 seconds you sneak past one (keep moving), 1 per block dug and 6 per ore, 8 per zombie killed (16 at night), 15 per container searched, 2 per 20 blocks driven, 10 per repaired barricade or turret, and 1 per 5 car health repaired. Bench work pays by what the materials are worth.
- **Death:** your gear drops where you died, as usual. 3 to 5 skills, picked at random, lose 40 to 60% of their levels and the XP on the way to the next one. Chat tells you which. Skills at level 0 are not picked. The other skills, the world, your base and your partner's skills stay as they are.
- **Bedrock:** digging speed goes up at level 25 and again at level 50, and Stealth every 5 levels. The game has no finer steps there.
- **No quick tricks:** placing and picking up barricades gives nothing. Building XP comes from making and repairing them.

## Module 6: how it works

Every new world is different: the seed decides the land, the roads, and where the ruins are how their streets run, and which buildings they get. The world goes on forever. The buildings themselves are ready-made pieces, so you will see the same types again.

The seas have dried up. Land is dead earth, sand dunes or ash, with cracked roads and dead trees. Caves and ores are still there. It never rains.

About every 250 blocks there is one of these:

| Place | What is there |
|---|---|
| **City** | Towers, offices, a mall, a hospital with a helipad and parking decks in the middle, then flats, shops and a church, then houses and trailers at the edge. A bank with a vault, a power station you can fix, and a subway underneath. Some cities are burned, overgrown or held by the military. Most kinds of loot |
| **Town** | A square with houses, trailers, shops and garages around it |
| **Airfield** | A runway, a hangar, a tower and a helipad. Aircraft parts, fuel, and usually two aircraft you can repair |
| **Farm** | Seeds, potatoes, carrots, animal fat, and a well with water |
| **Gas station** | Car parts, food, and two pumps that work with power |
| **Bunker** | A small concrete hut with stairs down. The best guns and ammo, medicine, food |
| **Oil rig** | A broken pump. Rebuild it for oil that never runs out |
| **Radio tower** | Military loot at the top. Climb the ladder |
| **Camp** | Mostly military and medical loot |
| **Plane crash** | A torn airliner. The quickest way to titanium |
| **Ruined reactor** | Uranium ore, and radiation. Bring a full Hazard Suit |
| **Locked bunker** | Only the Radio tells you where one is |
| **Bandit camp** | Walls, towers, turrets and armed bandits. Their stash is worth it |
| **Zombie tower** | Eight floors of zombies, a boss on the roof |
| **Safe zone** | Rare. Three traders and no monsters, see module 8 |

Car wrecks and broken walls with a barrel or two lie in between.

- **Loot is in barrels.** Each one is looted once, then it stays empty. Barrels you place yourself never fill.
- **Guns, ammo and car parts** can be found, so you can start before you have a bench.
- **Ground:** streets follow the land, and every building stands on its own foundation, so nothing hangs in the air.
- **Vehicles:** garages, warehouses, driveways, parking decks and farms can have a damaged car with a little fuel, and hospital roofs and airfields an aircraft. Repair it, fill it up and take it.
- **Zombies** wait inside the ruins and stay there until you come.
- **Medicine:** a Bandage heals 4 hearts and a First Aid Kit 10. Hold right-click. Clinics have them, or craft 2 Bandages from 2 String and 2 Paper.
- **Water** is rare on the surface. Look for farm wells, city parks and caves.
- **Find a place:** `/locate structure wl:city` (or `town`, `airfield`, `farm`, `gas_station`, `bunker`, `oil_rig`, `radio_tower`, `camp`, `crash`, `reactor`, `city_burned`, `city_overgrown`, `city_military`, `bandit_camp`, `zombie_tower`). This needs cheats.

## Module 7: how it works

Aircraft are built at the Aircraft Bench. Their parts are made there too, or found in hangars and plane crashes. Engines come from the Garage Bench.

| Aircraft | Seats | Top speed | Health | Tank | Trunk | Cost |
|---|---|---|---|---|---|---|
| Scout Helicopter | 2 | 68 km/h | 180 | 3 cans, 1000 blocks each | 27 slots | 1 Chassis, 1 Turbine, 1 Rotor Blades, 1 Control Panel, 1 Car Battery, 4 Steel Ingot |
| Transport Helicopter | 6 | 56 km/h | 380 | 5 cans, 650 blocks each | 54 slots | 2 Chassis, 2 Turbine, 2 Rotor Blades, 1 Control Panel, 2 Car Battery, 10 Titanium, 6 Steel Ingot |
| Scrap Plane | 2 | 101 km/h | 160 | 2 cans, 2200 blocks each | 27 slots | 1 Chassis, 1 Engine, 1 Propeller, 2 Wing Panel, 1 Control Panel, 1 Landing Gear, 1 Car Battery |
| Cargo Plane | 6 | 86 km/h | 420 | 5 cans, 1200 blocks each | 108 slots (Bedrock 54) | 3 Chassis, 2 Engine, 2 Propeller, 4 Wing Panel, 1 Control Panel, 2 Landing Gear, 2 Car Battery, 8 Titanium, 6 Steel Ingot |

Getting in, fuel, repairs, the trunk and picking it up all work like with cars.

| Helicopter | Java | Bedrock |
|---|---|---|
| Take off | Space | Jump, or just hold forward |
| Up | Space, or look up and hold W | Jump, or look up and push forward |
| Fly | W. It flies where you look, also up and down | the same |
| Backwards | S | the same |
| Down | Ctrl (sprint), or look down and hold S | Sneak (Shift), or look down and pull back |
| Get out in the air | Shift | Jump and Sneak together |
| Turn | Look there, or A and D | Look there. A and D fly sideways |

| Plane | Both editions |
|---|---|
| Take off | Hold W on a flat stretch. Once it is fast enough, look up a little or press Space (jump). On Bedrock it also lifts off by itself if you keep holding forward. The nose comes up first, then the wheels. The Scrap Plane needs about 23 blocks, the Cargo Plane about 33 |
| Fly | It slowly follows where you look. Look level and it keeps its height. A and D turn too. Climbing costs speed, diving gives some back |
| Up and down | Space and Ctrl on Java, Jump and Sneak on Bedrock. Down is a shallow angle: hold it until you are on flat ground and you land unharmed |
| Slow down | S |
| Too slow | Below 37 km/h (40 for the Cargo Plane) the nose drops. On Java the speed turns red. Hold W and keep some height |
| Land | Keep W held, come down at a shallow angle, let go just above the ground, then brake with S |

- **Everything builds up and fades out:** a helicopter lifts off slowly and drifts on for a second after you let go. A plane answers better the faster it flies, so pull out of a dive early.
- **Close to the ground** both come down slower by themselves.
- **Let go of everything** in a helicopter and it hangs still. That burns fuel too.
- **Getting out on Bedrock:** in the air Sneak means down, so it only gets the pilot out on the ground, or when the aircraft is broken or out of fuel. Passengers can always get out.
- **On a phone** a tap on Sneak counts as down for about half a second. Whether the buttons show up while flying was not tested on a real phone.
- **Jumping out** in the air opens a parachute. An empty helicopter comes down gently by itself. An empty plane glides on until it hits something.
- **Out of fuel** a helicopter drops fast and gets damaged. A plane can still glide.
- **Crashing** costs far more health than in a car. At 0 health it falls, blows up and hurts everyone inside. The wreck stays and can be repaired.
- **Highest point:** about y 300.
- **The view from behind** is farther away in every vehicle, and farthest in the big ones: 6 blocks on a bike, 20 in the Cargo Plane. On foot it is 4.

## Module 8: how it works

**Safe zones** are rare: about 1 in 24 of the places above, so expect to travel. A walled yard with watchtowers, two gates and three traders. The first visit is announced in chat with its coordinates.
- Monsters that come in are shot by the guards and drop nothing. Hordes, raiders and the helicopter leave you alone inside.
- Nobody can fight, build or break anything there. Java does that with adventure mode while you are inside.

**Traders** take **Scrap Metal** as money. Right-click (Bedrock: tap) one of them:

| Trader | Sells, with the price in scrap |
|---|---|
| **Gun Dealer** | 24 Pistol Ammo **12**, 12 Magnum Ammo **14**, 8 Shotgun Shells **10**, 20 Rifle Ammo **18**, Pistol **60**, Magnum **75**, Pump Shotgun **90**, SMG **100**, Assault Rifle **128**, Red Dot Sight **24**, Rifle Scope **48**, 2 Land Mine **24** |
| **Mechanic** | Fuel Can **14**, Repair Kit **16**, 4 Steel Ingot **24**, Wheel **14**, Car Battery **20**, Engine **48**, Chassis **56**, Rotor Blades **90**, 2 Steel Barricade **20**, Dirt Bike **128** |
| **Doctor** | 2 Bandage **10**, First Aid Kit **32**, 4 Bread **6**, 3 Steak **9**, Golden Apple **48**, Water Bucket **20**, 2 Oak Sapling **6**, 16 Torch **5** |

All of them buy: 8 Rotten Flesh **1**, 4 Steel Ingot **10**, Can of Crude Oil **3**, Engine **14**, Car Battery **5**, Gun Receiver **8**, Optic Lens **2**, Pistol **16**, Pump Shotgun **24**, SMG **20**, Assault Rifle **40**, 4 Iron Ingot **5**, 2 Gold Ingot **6**, Diamond **12**, Emerald **8**.

**Supply drops** come every 25 to 45 minutes, 90 to 160 blocks from a random player. There are four kinds. Chat tells you which one, how dangerous it is, how far and which way. `/trigger wl.drop` (Bedrock: `/wl:drop`) tells you again.

| Drop | Danger | How often | Guards, for one player | Inside |
|---|---|---|---|---|
| **Air Drop** | Low | 40% | 5 raiders | 8–11 things |
| **Crashed Helicopter** | Medium | 28% | 6 raiders, 1 heavy raider | 9–12 things |
| **Crashed Cargo Plane** | High | 20% | 5 walkers, 4 runners, 2 riots, 2 spitters, 1 tank | 12–16 things |
| **Downed Gunship** | Extreme | 12% | 8 raiders, 3 heavy raiders | 11–14 things |

- More guards come if more players are there. Raiders have 24 health and shoot from 20 blocks away. Heavy raiders have 60 health, hit harder and shoot from 24.
- The crate lands under a parachute when somebody is within 40 blocks. The other three lie there as a smoking wreck. A tall column of smoke marks all of them.
- Helicopters have aircraft parts and guns, the cargo plane has materials and defenses, the gunship has the heavy weapons. After 20 minutes it is all gone.

**Survivors** hold out in about one in ten buildings of a city, where a zombie would wait otherwise. That makes 1 to 5 per city. They have 40 health and shoot zombies and raiders from 16 blocks. You can't hurt them and they can't hurt you. Tap one: the first time you get two things, ammo, medicine or food. They only appear in cities nobody has been near yet.

**The hunter** is a black and red helicopter. It comes every 30 to 60 minutes, but only for somebody who has been alive for a whole Minecraft day (20 minutes).
- It circles you and fires bursts of 6 shots with 3 seconds in between. Get under a roof: it can't hit what it can't see and gives up after a minute, or after 4 minutes in any case.
- It has 240 health. A rifle is the best answer, it flies too far out for most turrets. Stay away from where it comes down.
- It leaves engines, rotor blades, steel and ammo.

Not on Peaceful. To try them: `/function wl:airdrop`, `wl:crash_heli`, `wl:crash_cargo`, `wl:crash_gunship`, `wl:hunter`, `wl:spawn/raider`, `wl:spawn/heavy`, `wl:spawn/survivor` (Bedrock: `/wl:airdrop`, `/wl:crash_heli`, `/wl:crash_cargo`, `/wl:crash_gunship`, `/wl:hunter`, `/summon wl:raider`, `wl:heavy`, `wl:survivor`), and `/place template wl:haven ~ ~-8 ~` (Bedrock: `/structure load wl:haven ~ ~-8 ~`).

## Good to know

- Java has no custom items, so materials are renamed music discs and pottery sherds that vanilla recipes never use.
  A real *otherside*, *Pigstep* or similar disc can therefore be used in the Workbench and the furnace. The benches with slots can't be fooled.
- Java 26.3 should work, but only 26.2 and 26.4.1 were tested.
- On Bedrock, steering with real controls and how the cars, aircraft, traders, raiders, the skill page, the sky and the fog look on screen were not tested.
- To change recipes, prices or drops, edit `tools/wasteland/data.py` (guns: `guns.py`, cars: `cars.py`, electricity: `power.py`, skills: `skills.py`, ruins and loot: `world.py`, traders, air drops and the hunter: `people.py`), then run `python tools/wasteland/build_java.py` and `python tools/wasteland/build_bedrock.py`.

## Testing

`bash test_servers/wasteland/java.sh` and `bash test_servers/wasteland/bedrock.sh` (Git Bash) play the packs with a fake player on Mojang's servers.
They lay out every recipe, build everything at every bench, check every drop, shoot every gun, let every zombie attack every kind of wall, drive, crash and repair every car, take off, fly, land and crash every aircraft, earn, use and lose every skill, build new worlds, visit every kind of ruin and search it, buy and sell every offer in a safe zone, fetch all four supply drops, talk to a survivor and shoot down the hunter.
`python test_servers/wasteland/sounds.py` measures every sound and complains about high whistling ones.
`java.sh lag` measures how long a tick takes with 200 zombies after one player.
On Linux, `bedrock.sh` needs the Bedrock server unpacked in `test_servers/bedrock`, and `java.sh` needs Java 25 and a `server.jar` in `test_servers/java_26.2` and `test_servers/java_26.4.1`, each started once.
Bedrock's fake player can't steer a car, so there the test supplies the keys and the movement. For aircraft it supplies only the keys.
`bash test_servers/wasteland/shots.sh` takes screenshots in the real Java 26.4.1 game. The Bedrock look was not checked on a screen.
