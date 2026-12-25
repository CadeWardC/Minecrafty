"""Bedrock armor (what it does and what it looks like) and the red dot of a laser. Called by build_bedrock.py. Bombs fly as entities, see bedrock_undead.py."""
from PIL import Image
import gear
from gear import ARMOR, PIECES, SLOTS

def build(B):
    w, BP, RP, FMT = (B[k] for k in ("w", "BP", "RP", "FMT")); where = dict(head="slot.armor.head", chest="slot.armor.chest", legs="slot.armor.legs", feet="slot.armor.feet")
    hides = dict(helmet="helmet", chestplate="chest", leggings="leg", boots="boot")
    for a in ARMOR:
        for legs in (0, 1): w(RP, f"textures/models/armor/wl_{a}_{legs + 1}.png", gear.worn(a, legs))
    for k, d in PIECES.items():
        w(BP, f"items/{k}.json", {"format_version": FMT, "minecraft:item": {"description": {"identifier": f"wl:{k}", "menu_category": {"category": "equipment"}},
            "components": {"minecraft:icon": f"wl_{k}", "minecraft:display_name": {"value": f"item.wl:{k}"}, "minecraft:max_stack_size": 1, "minecraft:wearable": {"slot": where[d["slot"]], "protection": d["points"]}, "minecraft:durability": {"max_durability": d["wear"]}}}})
        w(RP, f"attachables/{k}.json", {"format_version": "1.8.0", "minecraft:attachable": {"description": {"identifier": f"wl:{k}", "materials": {"default": "armor", "enchanted": "armor_enchanted"},
            "textures": {"default": f"textures/models/armor/wl_{d['set']}_{2 if d['piece'] == 'leggings' else 1}", "enchanted": "textures/misc/enchanted_item_glint"}, "geometry": {"default": f"geometry.humanoid.armor.{d['piece']}"},
            "scripts": {"parent_setup": f"variable.{hides[d['piece']]}_layer_visible = 0.0;"}, "render_controllers": ["controller.render.armor"]}}})
    dot = Image.new("RGBA", (8, 8), (0, 0, 0, 0))
    for x in range(8):
        for y in range(8):
            r = ((x - 3.5) ** 2 + (y - 3.5) ** 2) ** .5
            if r < 3.9: dot.putpixel((x, y), (255, 40, 30, 255 if r < 2.2 else 130))
    w(RP, "textures/particle/wl_laser.png", dot)
    w(RP, "particles/laser.json", {"format_version": "1.10.0", "particle_effect": {"description": {"identifier": "wl:laser", "basic_render_parameters": {"material": "particles_blend", "texture": "textures/particle/wl_laser"}},
        "components": {"minecraft:emitter_rate_instant": {"num_particles": 1}, "minecraft:emitter_lifetime_once": {"active_time": .1}, "minecraft:emitter_shape_point": {}, "minecraft:particle_lifetime_expression": {"max_lifetime": .13},
            "minecraft:particle_appearance_billboard": {"size": [.045, .045], "facing_camera_mode": "lookat_xyz", "uv": {"texture_width": 8, "texture_height": 8, "uv": [0, 0], "uv_size": [8, 8]}}}}})
