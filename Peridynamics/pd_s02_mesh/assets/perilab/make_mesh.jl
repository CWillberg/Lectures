# Seminar 2 – 5 x 5 grid, dx = 1 mm, thickness 1 mm
include("pdmesh.jl")
pts = grid2d(5.0, 5.0, 1.0)
write_mesh("grid5.txt", pts)
write_nodeset("ns_left.txt",  pts, p -> p.x < 1.0)
write_nodeset("ns_right.txt", pts, p -> p.x > 4.0)
for delta in (1.5, 2.015)
    n = count_neighbours(pts, delta)
    println("delta = $delta: neighbours ", reshape(n, 5, 5)', "  bonds ", sum(n) ÷ 2)
end
