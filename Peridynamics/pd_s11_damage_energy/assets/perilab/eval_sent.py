# eval_sent.py sent.e sent_curve.csv – peak force and crack length over time
# Note: the CSV columns are opening (x, y) and force (x, y); force y is column 6.
import csv
import sys

import numpy as np
from read_exodus import load

R = np.array([[float(v) for v in r if v] for r in list(csv.reader(open(sys.argv[2])))[1:]])
u, F = R[:, 1], -R[:, 5]
i = np.argmax(F)
print("F_max = %.0f N at u = %.4f mm (each grip)" % (F[i], u[i]))
t, x, y, V, k = load(sys.argv[1])
for n in range(1, k + 1):
    D = V["Damage"][n]
    c = (D > 0.3) & (abs(y - 25) < 1.5)
    print("t = %.2e  crack tip x = %.1f mm" % (t[n], x[c].max() if c.any() else 0.0))
