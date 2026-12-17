# quadrature.py – discrete bond sums of a regular 2D grid vs. the continuum integral
# bond-based, uniaxial strain: C11 ~ sum cos^4/|xi| ... (Seminar 5, Exercise 2)
import numpy as np
for m in (1, 2, 3, 6):
    d = m + 0.015
    S11 = S12 = 0.0
    for i in range(-m - 1, m + 2):
        for j in range(-m - 1, m + 2):
            r = np.hypot(i, j)
            if 0 < r <= d:
                S11 += i**4 / r**3
                S12 += i * i * j * j / r**3
    R11 = S11 / (np.pi * d**3 / 4)
    nu = S12 / S11
    print("m=%d  neighbours sum: R11=%.3f  nu=%.3f  E/E0=%.3f" % (m, R11, nu, R11 * (1 - nu**2) / (8 / 9)))
