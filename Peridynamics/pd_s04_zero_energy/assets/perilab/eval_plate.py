# eval_plate.py plate.e plate_curve.csv – strains from a linear fit in the plate centre
import csv
import sys

import numpy as np
from read_exodus import load

t, x, y, V, k = load(sys.argv[1])
ux, uy = V["Displacementsx"][k], V["Displacementsy"][k]
m = (x > 15) & (x < 35) & (y > 10) & (y < 40)
A = np.c_[x[m], y[m], np.ones(m.sum())]
cx = np.linalg.lstsq(A, ux[m], rcond=None)[0]
cy = np.linalg.lstsq(A, uy[m], rcond=None)[0]
exx, eyy = cx[0], cy[1]
F = float(list(csv.reader(open(sys.argv[2])))[-1][0])
res = np.r_[ux[m] - A @ cx, uy[m] - A @ cy]
noise = np.sqrt((res**2).mean()) / abs(ux[m]).mean()
print("F = %.1f N  eps_xx = %.4e  eps_yy = %.4e  E_eff = %.0f MPa  nu_eff = %.3f  noise = %.2f %%"
      % (F, exx, eyy, F / (50 * exx), -eyy / exx, 100 * noise))
