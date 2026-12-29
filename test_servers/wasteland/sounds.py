"""Measures every Wasteland sound: nothing may whistle. usage: python test_servers/wasteland/sounds.py"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../tools/wasteland"))
import numpy as np, guns, undead, cars
bad = 0
for k, x in {**guns.sounds(), **undead.sounds(), **cars.sounds()}.items():
    X = np.abs(np.fft.rfft(x * np.hanning(len(x)))) ** 2; f = np.fft.rfftfreq(len(x), 1 / guns.SR); hi = f > 1000
    high = X[hi].sum() / X.sum(); top = f[hi][np.argmax(X[hi])]; tone = X[abs(f - top) < max(20, 2 / (len(x) / guns.SR))].sum() / X.sum()      # how much of it is above 1 kHz, and how much of that is one note
    ok = tone < .08 or k.startswith("reload") or k in ("spin", "shell", "blocked"); bad += not ok            # metal clicks may ring a moment
    print("  ok  " if ok else "  FAIL", f"{k:14} loudest at {f[np.argmax(X)]:5.0f} Hz, above 1 kHz {high:4.0%}, strongest note up there {top:5.0f} Hz with {tone:4.1%}")
print("RESULT", f"{bad} FAILED" if bad else "ALL OK"); sys.exit(bad > 0)
