"""Bedrock: the Workbench is a crafting table of its own, the other five benches are blocks with slots (see benchui.py), and their screens get a picture."""
import benchui as U, guns, skills
from data import BENCHES, BENCH_OF, GRIDS, LETTERS, RECIPES, TABS, name
from PIL import Image, ImageDraw

# Every bench has a different number of rows. The screens can only tell them apart by that: the game does not let them look at the title.
ROWS = {k: i + 1 for i, k in enumerate(("attach_bench", "gun_bench", "garage_bench", "air_bench", "elec_bench"))}
def slots(k): return ROWS[k] * 9                          # its slots, the recipe book and the result come first. The rest is never seen, and what lands there is put where it belongs
def opens(k):
    """What happens when somebody taps the bench."""
    if k == "workbench": return {"minecraft:crafting_table": {"table_name": f"tile.wl:{k}.name", "crafting_tags": ["wl_workbench", "crafting_table"]}}
    return {"minecraft:block_entity": {"container": {"slot_count": slots(k), "title": f"wl.ui.{k}", "show_ui_on_interaction": True}}}
def config(B):
    long = {v: k for k, v in guns.SLOTS.items()}; out = {}
    for b, s in U.SLOTS.items():
        out[b] = dict(slots=[dict(id=long.get(i, i), label=n, fits=a, **({"gun": True} if i == "gun" else {})) for i, (n, _, a) in s.items()], makes=[], size=slots(b))
        for i, r, n, p in U.MAKES.get(b, ()):
            t = TABS[RECIPES[i][0]][0]; out[b]["makes"].append(dict(item=r, n=n, parts={q: list(v) for q, v in p.items()}, skill=skills.TAB_SKILL.get(t, "mechanics"), xp=skills.craft_xp({k: x for k, x in p.values()}), icon=B["icon"](r)))
    return out

def build(B):
    w, BP, RP, recipe, ing, UN, art = (B[k] for k in ("w", "BP", "RP", "recipe", "ing", "UN", "art"))
    # ---- recipes that only work on the Workbench ----
    seen = {}
    for t, r, n, c in RECIPES:
        if TABS[t][0] not in GRIDS: continue
        i = seen[r] = seen.get(r, -1) + 1
        ids = B["IDS_OF"](r)
        recipe(f"bench_{r}" + (f"_{i}" if sum(q[1] == r and TABS[q[0]][0] in GRIDS for q in RECIPES) > 1 else ""), "shaped", ["wl_workbench"], {"pattern": list(c.shape), "key": {q: ing({"copper": "copper_ingot"}.get(LETTERS[q], LETTERS[q])) for q in dict.fromkeys("".join(c.shape).replace(" ", ""))}, "result": {"item": ids, "count": n}, **UN})
    # ---- two things that only exist on a screen ----
    for k, im in U.icons().items():
        w(RP, f"textures/items/wl/{k}.png", im)
        w(BP, f"items/{k}.json", {"format_version": B["FMT"], "minecraft:item": {"description": {"identifier": f"wl:{k}", "menu_category": {"category": "none"}}, "components": {"minecraft:icon": f"wl_{k}", "minecraft:display_name": {"value": f"item.wl:{k}"}, "minecraft:max_stack_size": 1}}})
    # ---- the pictures: one for a computer, where the slots are 18 wide like on Java, and one for a phone, where they are 26 wide and the result sits below ----
    A = art.items(); A["gun"] = guns.side(guns.shape("pistol", "none")); screens = {}
    for k in U.SLOTS:
        w(RP, f"textures/ui/wl/{k}.png", U.picture(k, A)); w(RP, f"textures/ui/wl/{k}_touch.png", U.touch(k, A))
        cells = [q for _, q, _ in U.SLOTS[k].values()] + ([U.BOOK, U.RESULT] if k != "attach_bench" else [])
        one = lambda i, at, base, more: {f"slot_{i}@{base}": {"$item_collection_name": "container_items", "collection_index": i, "offset": list(at), "anchor_from": "top_left", "anchor_to": "top_left", "$background_images": "common.empty_panel", **more}}
        panel = lambda size, tex, l: {"type": "panel", "size": size, "anchor_from": "top_left", "anchor_to": "top_left", "controls": [{"picture": {"type": "image", "texture": f"textures/ui/wl/{tex}", "size": ["100%", "100%"], "layer": 1}},
            {"slots": {"type": "collection_panel", "collection_name": "container_items", "size": ["100%", "100%"], "layer": 2, "controls": l}}]}
        screens[f"wl_{k}"] = panel([U.W, U.H], k, [one(i, (U.xy(q)[0] - 1, U.xy(q)[1] - 1), "common.container_item", {}) for i, q in enumerate(cells)])
        screens[f"wl_{k}_touch"] = panel(list(U.TOUCH), f"{k}_touch", [one(i, U.touch_xy(k, q), "common.pocket_ui_container_item", {"size": [26, 26], "$cell_image_size": [26, 26], "$item_renderer_panel_size": [26, 26]}) for i, q in enumerate(cells)])
    half = {"type": "panel", "size": ["50%", "100%-27px"], "offset": [0, 27], "anchor_from": "top_middle", "anchor_to": "top_left"}
    for k in U.SLOTS:
        screens[f"wl_{k}_half"] = {**half, "controls": [{f"wl_{k}_touch@data_driven_container.wl_{k}_touch": {"anchor_from": "center", "anchor_to": "center"}}]}
        screens[f"wl_{k}_top"] = {"type": "panel", "size": ["100%", "100%"], "controls": [{f"wl_{k}@data_driven_container.wl_{k}": {"offset": [0, -11]}}]}
    screens["wl_any_half@data_driven_container.pocket_half_screen"] = {"anchor_from": "top_middle", "$pane_collection": "container_items"}
    screens["wl_any_top"] = {"type": "panel", "size": ["100%", "100%"], "controls": [{"item_grid@data_driven_container.item_grid": {"offset": [7, 10]}}]}
    # the same switch the game uses for the height of its own panel. Anything with six rows looks as always
    pick = lambda what, more: [{"requires": f"$container_rows_{n}", f"$wl_{what}": f"data_driven_container.wl_{k}_{what}", **more} for k, n in ROWS.items()]
    w(RP, "ui/data_driven_container_screen.json", {"namespace": "data_driven_container", **screens,
        "panel_top_half": {"controls": [{"container_label@data_driven_container.container_label": {"layer": 9}}, {"slots@$wl_top": {}}]},
        "desktop_panel": {"$wl_top|default": "data_driven_container.wl_any_top", "variables": pick("top", {"$container_root_size": [176, 148], "$container_top_half_size": ["100%", 60]}) + [{"requires": "$container_rows_6", "$container_root_size": [176, 220], "$container_top_half_size": ["100%", 132]}]},
        "pocket_panel": {"$wl_half|default": "data_driven_container.wl_any_half", "variables": pick("half", {}), "controls": [
            {"container_gamepad_helpers@common.container_gamepad_helpers": {"layer": 3}}, {"header@data_driven_container.pocket_header_area": {"layer": 2}}, {"bg@data_driven_container.pocket_background_panel": {"layer": 0}},
            {"inventory@data_driven_container.pocket_half_screen": {"$container_size": 36, "$pane_collection": "combined_hotbar_and_inventory_items"}},
            {"container@$wl_half": {"layer": 4}},
            {"selected_item_details_factory@common.selected_item_details_factory": {}}, {"item_lock_notification_factory@common.item_lock_notification_factory": {"$offset": [0, "85%"]}}, {"gamepad_cursor@common.gamepad_cursor_button": {}},
            {"inventory_selected_icon_button@common.inventory_selected_icon_button": {}}, {"hold_icon@common.inventory_take_progress_icon_button": {}}, {"flying_item_renderer@common.flying_item_renderer": {"layer": 12}}]}})
    return [f"wl.ui.{k}={BENCHES[k]['name']}" for k in U.SLOTS] + ["item.wl:ui_book=Recipes", "item.wl:ui_more=Something is missing"]
