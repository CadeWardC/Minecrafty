# Minecrafty

Two Minecraft projects, each for Java and Bedrock.

**[Wasteland website and downloads](https://cadewardc.github.io/Minecrafty/)**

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

`get_minecraft.py` downloads Minecraft 26.2 and 26.4.1 from Mojang, because the Java build reads the original world settings from them. It isn't needed on a PC where the launcher has already installed both.

The tests in `test_servers` run on Windows and Linux. They need Minecraft's servers, which are not in this repository. [Wasteland_README.md](../Wasteland_README.md) says where to put them.
