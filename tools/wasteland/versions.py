"""Where the Minecraft versions are: the launcher's folder on Windows, a folder in the project anywhere else."""
import os
VERSIONS = os.path.join(os.environ["APPDATA"], ".minecraft", "versions") if "APPDATA" in os.environ else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".minecraft_versions")
