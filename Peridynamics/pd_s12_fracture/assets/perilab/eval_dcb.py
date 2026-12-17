# eval_dcb.py dcb.e dcb_curve.csv [U T] – load point force vs. opening, crack tip position
# U: end displacement of each arm (1.5 mm), T: ramp time (2e-3 s); CSV rows are equidistant in time.
import csv
import sys

import numpy as np
from read_exodus import load

U, T = (float(sys.argv[3]), float(sys.argv[4])) if len(sys.argv) > 4 else (1.5, 2.0e-3)
R = np.array([[float(v) for v in r if v] for r in list(csv.reader(open(sys.argv[2])))[1:]])
F = -R[:, 1]                                   # force y on the upper load points
u = U * np.arange(1, len(F) + 1) / 200         # 200 CSV outputs over T
i = np.argmax(F)
print("F_max = %.1f N at u = %.3f mm (each arm)" % (F[i], u[i]))
t, x, y, V, k = load(sys.argv[1])
for n in range(1, k + 1):
    D = V["Damage"][n]
    c = (D > 0.3) & (abs(y) < 1.5)
    print("u = %.3f mm  crack tip x = %.1f mm" % (U * t[n] / T, x[c].max() if c.any() else 0.0))
