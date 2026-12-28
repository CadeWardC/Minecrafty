"""What the Bedrock screen shows above and next to the hotbar for a line of text. The game can't look into its own $actionbar_text, only into a copy."""
import json, os, re, sys
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../.."); sys.path.insert(0, R + "/tools/wasteland")
import bedrock_guns as B, guns
ui = json.load(open(R + "/Wasteland_Addon/Wasteland_RP/ui/hud_screen.json", encoding="utf8")); bad = 0
def ok(c, t): global bad; bad += not c; print("  ok  " if c else "  FAIL", t)
def shown(text):
    out = []
    for c in ui["hud_actionbar_text"]["controls"]:
        (k, d), = c.items(); m = re.fullmatch(r"(\(not )?\(\((\$\w+) - '([^']*)'\) = (\$\w+)\)\)?", d["visible"]); v = d.get(m[2], "") if m[2] == m[4] else ""
        same = v != "$actionbar_text" or text.replace(m[3], "") == text      # not a copy: the game finds nothing in it
        if same != bool(m[1]): out.append(k.split("@")[0])
    return out
ok(shown("§eNothing yet") == ["wl_plain"], "a message stays in the middle"); ok(shown(B.AMMO + "§f9§7/40") == ["wl_ammo"], "ammo of a pistol: right of the hotbar only"); ok(shown(B.AMMO) == ["wl_ammo"], "gun put away")
for n, m in zip(guns.MODES, B.MODES): ok(shown(B.AMMO + m + "+5 XP\n§f9§7/40") == ["wl_ammo", f"wl_mode_{n.lower()}"], f"{n}: ammo right, {n} left"); ok(ui["hud_actionbar_text"]["controls"][2 + guns.MODES.index(n)][f"wl_mode_{n.lower()}@hud.wl_bar_mode"]["$mode"] == n, n + " says so")
for t in ("wl_ammo", "wl_mode"): x = ui[{"wl_ammo": "wl_bar_ammo", "wl_mode": "wl_bar_mode"}[t]]["offset"][0]; ok(abs(x) >= 102, f"{t} is clear of the hotbar: {x}")
print("RESULT", f"{bad} FAILED" if bad else "PASS")
