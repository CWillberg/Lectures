# SENT plate 50 x 50 mm with edge crack a = 10 mm at y = 25 (Seminars 10–11)
# Blocks: 1 bottom grip, 3 top grip, 2 lower half, 5 strip above the crack, 4 rest.
# The pre-crack = interblock critical value ~0 between blocks 2 and 5.
include("pdmesh.jl")
W, dx, a, delta = 50.0, 1.0, 10.0, 3.015
function blk(x, y)
    y < 3 && return 1
    y > W - 3 && return 3
    y < 25 && return 2
    (x < a && y < 25 + delta + 1) && return 5
    return 4
end
pts = grid2d(W, W, dx; block=blk)
write_mesh("sent.txt", pts)
println("bottom: ", write_nodeset("ns_bottom.txt", pts, p -> p.y < 3))
println("top   : ", write_nodeset("ns_top.txt", pts, p -> p.y > W - 3))
println("points: ", length(pts))
