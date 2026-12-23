# Bed Wars for Minecraft

| Folder | For | Version |
|---|---|---|
| `BedWars_Datapack` | Java Edition | 26.2 to 26.4.1 (tested on both) |
| `BedWars_Addon` | Bedrock Edition (Windows, console, mobile) | 1.26.70 and newer |
| `BedWars_Java_ResourcePack` | Java players: hides the shop minecarts (optional) | 26.1 and newer |
| `test_servers` | Test servers. Not needed to play | |
| `tools` | Scripts that build both packs. Not needed to play | |

**Use a new world made just for Bed Wars.** Players lose everything they carry when a match starts.

## Install: Java

1. Create a world with cheats on, then quit it.
2. Copy the `BedWars_Datapack` folder into that world's `datapacks` folder
   (Singleplayer > select the world > Edit > Open World Folder).
3. Open the world and run `/function bw:lobby`. That brings every player on the server into the lobby and makes you the host.
   Anyone carrying items gets a warning with a button to leave and keep them.
4. If chat says the void arena is not loaded, save, quit and open the world once more.

The menu's *Join lobby* button and `/trigger bw.lobby` do the same for the host, or for anyone while no host is online.
Other players only bring themselves.

Friends who arrive later join with `/trigger bw.menu set 1`, or by clicking the red villager in the lobby.

## Install: Bedrock

1. Double-click `BedWars_Addon/BedWars.mcaddon`.
2. Create a world and turn on **Bed Wars (Behavior)** under Behavior Packs. The resource pack comes with it.
3. In the world, type `/bw:menu` and pick **Join lobby**. The first person to open the menu is the host.

Other commands: `/bw:lobby` (brings everyone in), `/bw:join`, `/bw:leave`, `/bw:start`, `/bw:reset`.

## Put it on a server

| Server | Unzip this into the server's folder |
|---|---|
| Java | [`BedWars_Java_Server.zip`](docs/download/BedWars_Java_Server.zip) |
| Bedrock Dedicated Server | [`BedWars_Bedrock_Server.zip`](docs/download/BedWars_Bedrock_Server.zip) |

Each zip has a text file with the few lines to set in `server.properties`. Both need a new world.
For a Realm or a rented Bedrock server, create the world with the add-on on your own device and upload it.
After changing a pack, run `python tools/server_zips.py` to make the zips again.

## Play

- **Mode:** Free for All, or teams of 2, 3 or 4.
- **Islands:** players divided by team size, rounded up, from 2 to 16. Diamond islands and emerald generators grow with it.
- **Maps:** Sakura, Frost, Inferno, Desert, Lagoon or random.
- **Layouts:** where the islands go. Any layout works with any map. The menu starts on Classic.

  | Layout | What it does |
  |---|---|
  | Classic | The original ring. Diamonds sit between neighbours |
  | Diamond Path | A diamond island between every team and the emeralds |
  | Rush | Islands close to the middle, diamonds out at the edge |
  | Neighbors | Islands in close pairs, with wide gaps and diamonds between the pairs. With an odd number, one island has no close neighbour |
  | Far Apart | Long bridges everywhere, diamonds circle the middle |
  | Random | A different layout every match |

  Rush and Neighbors spread out again when there are many islands, because they need the room.
- **Shops:** right-click a shop villager to open its menu, left for items and right for team upgrades. Take an item out to buy it, or take a tab icon to switch page.
  Bedrock also has chests on the counters that open the same menus.
  On Java the click works through a chest minecart that sits on the villager while you look at it.
  Every player should put `BedWars_Java_ResourcePack.zip` in their `resourcepacks` folder and turn it on. Without it the shop works, but you see the minecart.
  The pack hides every minecart in the game, so turn it off for other worlds.
  Two players using the same chest see the same page, so use one chest each.
- **Leave:** when the host picks *Leave*, everyone leaves and a running match is stopped. Other players only take themselves out. Java operators can also run `/function bw:leave`.
- **Reset:** automatic after each match, or use *Reset / stop game* in the menu (Java: `/function bw:reset`).
- **Alone?** Start with one player for a practice match that does not end when nobody else is there.

| Generator | Rate |
|---|---|
| Forge | 1 iron per second, 1 gold per 3 seconds. Upgrades: +50%, +100%, emeralds every 30s, +200% |
| Diamond | every 30s, then 24s (6:00), then 12s (18:00) |
| Emerald | every 70s, then 50s (12:00), then 30s (24:00) |

All beds break at 30:00, dragons come at 40:00, and the match is a draw at 50:00.

## Good to know

- Java: during a match the pack changes game rules and puts them back afterwards. It also sets the time to noon and difficulty to normal, and leaves those.
- A bare hand can only break wool, wood planks and beds. Everything else needs something in your hand.
- Bedrock: sneak to place blocks against a bed.
- Bedrock: a Bed Bug may chase its own team, but it can't hurt them.
- To change prices, rates or maps, edit `tools/bwmap.py`, then run `python tools/build_datapack.py` and `python tools/build_addon.py`.

## Testing

The Bedrock chest shops, the Desert and Lagoon maps and the new layouts have not been tested in the game yet.
The Java shop menus passed a bot test on 26.4.1 (`V=26.4.1 bash test_servers/harness/run.sh shop`). The older tests still use the old shop menus and need updating.

Before those changes, both packs were played through on Mojang's own servers (Java 26.2 and 26.4.1, Bedrock 1.26.71) with fake players.
That covered shops, upgrades, traps, building, TNT, deaths, beds, wins and resets. How it looks and feels on a real screen was not tested.
`test_servers` holds those servers and the tests. It is not needed to play and can be deleted.
To run the tests again, use Git Bash: `bash test_servers/harness/run.sh` (Java) and `bash test_servers/harness/bedrock.sh` (Bedrock).

## Sources for the numbers

Prices, caps, emerald rates and most timings follow the defaults of the open-source plugin
[BedWars1058](https://github.com/andrei1058/BedWars1058). Diamond rates come from
[this Hypixel guide](https://hypixel.net/threads/guide-tool-an-updated-guide-on-bedwars.3617022/).
Hypixel's own wiki could not be read, so some prices are from general knowledge and may differ from today's server.
