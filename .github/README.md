# Minecrafty

Two Minecraft projects, each for Java and Bedrock.

**[Wasteland website and downloads](https://cadewardc.github.io/Minecrafty/)** · **[Wiki](https://cadewardc.github.io/Minecrafty/wiki/)**

| Project | What it is | Read more |
|---|---|---|
| **Wasteland** | Co-op survival in a ruined world: guns, zombies, cars, aircraft, skills | [Wasteland_README.md](../Wasteland_README.md) |
| **Bed Wars** | Bed Wars matches with a lobby and shops | [README.md](../README.md) |

## Work on Wasteland on another computer or in the cloud

You need Python 3.10 or newer.

```
pip install -r requirements.txt
python tools/wasteland/get_minecraft.py
python tools/wasteland/build_java.py
python tools/wasteland/build_bedrock.py
```

## The website and wiki

The website is in `docs`. The wiki in `docs/wiki` is made from the same numbers as the packs, so don't edit it by hand:

```
python tools/wiki/build.py
```

The texts are in `tools/wiki/build.py`. Run `tools/wiki/pictures.py` too after changing a building, an item picture or a gun, and `tools/wiki/render.js` before it after changing a model.
The action *Website* builds the wiki, checks its links and publishes everything on every push to `main`. It needs **Settings > Pages > Source** set to **GitHub Actions**.

## Good to know

`get_minecraft.py` downloads Minecraft 26.2 and 26.4.1 from Mojang, because the Java build reads the original world settings from them. It isn't needed on a PC where the launcher has already installed both.

The tests in `test_servers` run on Windows and Linux. They need Minecraft's servers, which are not in this repository. [Wasteland_README.md](../Wasteland_README.md) says where to put them.
