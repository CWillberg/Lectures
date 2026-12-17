# Plate 50 x 50 mm, dx = 1 mm, tension in x (Seminars 6–8)
# Blocks: 1 left grip (x < 3), 2 plate, 3 right grip (x > 47)
include("pdmesh.jl")
W, dx = 50.0, 1.0
pts = grid2d(W, W, dx; block=(x, y) -> x < 3 ? 1 : (x > W - 3 ? 3 : 2))
write_mesh("plate.txt", pts)
println("left : ", write_nodeset("ns_left.txt", pts, p -> p.x < 3))
println("right: ", write_nodeset("ns_right.txt", pts, p -> p.x > W - 3))
println("pin  : ", write_nodeset("ns_pin.txt", pts, p -> p.x < 3 && abs(p.y - 24.5) < 0.1))
