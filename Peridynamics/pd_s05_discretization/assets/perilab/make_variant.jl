# Seminar 5 – strip variants: julia make_variant.jl L H dx m
#   writes bar.txt, ns_left.txt, ns_right.txt; set Horizon = m*dx + 0.015*dx in bar.yaml
include("pdmesh.jl")
L, H, dx, m = parse.(Float64, ARGS)
b = 3.0                               # loaded layer at both ends: 3 mm
pts = grid2d(L, H, dx; t=1.0, block=(x, y) -> x < b ? 1 : (x > L - b ? 3 : 2))
write_mesh("bar.txt", pts)
write_nodeset("ns_left.txt", pts, p -> p.x < b)
write_nodeset("ns_right.txt", pts, p -> p.x > L - b)
println("points: ", length(pts), "   Horizon: ", round((m + 0.015) * dx, digits=4))
