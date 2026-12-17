# Seminar 3 – bar (2D strip) for PeriLab
include("pdmesh.jl")
L, H, dx = 100.0, 10.0, 1.0           # mm
pts = grid2d(L, H, dx; t=1.0, block=(x, y) -> x < 3dx ? 1 : (x > L - 3dx ? 3 : 2))
write_mesh("bar.txt", pts)
println("left  : ", write_nodeset("ns_left.txt",  pts, p -> p.x < 3dx))
println("right : ", write_nodeset("ns_right.txt", pts, p -> p.x > L - 3dx))
println("points: ", length(pts))
