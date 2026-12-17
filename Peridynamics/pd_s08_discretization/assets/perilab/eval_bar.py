# eval_bar.py – evaluate the strip in tension (Seminar 3/5)
# usage: python3 eval_bar.py bar.e bar_curve.csv H
#   strain from a linear fit of u_x in the middle 40 % of the strip,
#   reaction force = last value of the compute class "Reaction" (sum over block 1)
import csv
import sys

import numpy as np
from read_exodus import load

t, x, y, V, k = load(sys.argv[1])
H = float(sys.argv[3])
ux, uy = V["Displacementsx"][k], V["Displacementsy"][k]
L = x.max() + x.min()
mid = (x > 0.3 * L) & (x < 0.7 * L)
eps = np.polyfit(x[mid], ux[mid], 1)[0]
rows = [r for r in csv.reader(open(sys.argv[2]))][1:]
F = float(rows[-1][0])
top = uy[mid & np.isclose(y, y.max())].mean()
bot = uy[mid & np.isclose(y, y.min())].mean()
nu = -(top - bot) / (y.max() - y.min()) / eps
print("t = %.3e  u_end = %.5f  F = %.1f  eps = %.4e  E_eff = %.0f  nu_eff = %.3f"
      % (t[k], ux.max(), F, eps, F / (H * eps), nu))
