# read_exodus.py – read PeriLab Exodus output with Python (needs netCDF4 and numpy)
# usage:  python3 read_exodus.py result.e            -> list of variables, last step
#         from read_exodus import load; t, x, y, V, k = load("result.e")
import sys
import numpy as np
from netCDF4 import Dataset


def load(f):
    """Returns times t, coordinates x, y, dict V of nodal variables (V[name][step]) and
    the index k of the last written step (PeriLab may leave empty steps at the end)."""
    d = Dataset(f)
    d.set_auto_mask(False)
    names = ["".join(c.decode() for c in n if c).strip() for n in d["name_nod_var"][:]]
    t = d["time_whole"][:]
    x, y = d["coordx"][:], d["coordy"][:]
    V = {n: d["vals_nod_var%d" % (i + 1)][:] for i, n in enumerate(names)}
    k = int(np.argmax(t))
    return t, x, y, V, k


if __name__ == "__main__":
    t, x, y, V, k = load(sys.argv[1])
    print("last step %d, t = %.4e" % (k, t[k]))
    for n, v in V.items():
        print("%-25s min %.4e  max %.4e" % (n, v[k].min(), v[k].max()))
