from pathlib import Path
import sys

PATH_TO_ASSET_ENUMS = Path(__file__).parent.parent.parent.resolve() / "SurfacePsycho/assets"
if not PATH_TO_ASSET_ENUMS.is_dir():
    print(f"Error: '{PATH_TO_ASSET_ENUMS}' is not a directory.")

sys.path.insert(1, str(PATH_TO_ASSET_ENUMS))
from asset_list import ASSET_NODE_GROUPS

wiki_dir = Path(__file__).parent.parent.resolve()
wiki_assets = wiki_dir / "gn-assets"
if not wiki_assets.is_dir():
    print(f"Error: '{wiki_assets}' is not a directory.")

for asset in ASSET_NODE_GROUPS:
    path = wiki_assets / f"{asset}.md"
    try:
        file = open(path, 'r')
    except IOError:
        file = open(path, 'w')