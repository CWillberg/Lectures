# DCB specimen (Seminar 12): L = 100 mm, two arms of h = 10 mm, pre-crack a along y = 0
# usage: julia make_dcb.jl a dx      e.g. julia make_dcb.jl 30 1.0
# Blocks: 1 lower arm (x < a, y < 0), 2 upper arm (x < a, y > 0), 3 rest.
# The pre-crack = interblock critical value ~0 between blocks 1 and 2.
include("pdmesh.jl")
a, dx = parse.(Float64, ARGS)
L, h = 100.0, 10.0
pts = grid2d(L, 2h, dx; block=(x, y) -> x < a ? (y < h ? 1 : 2) : 3)
pts = [(x=p.x, y=p.y - h, block=p.block, volume=p.volume) for p in pts]   # y from -h to h
write_mesh("dcb.txt", pts)
println("top  : ", write_nodeset("ns_top.txt", pts, p -> p.x < 2 && p.y > 0))
println("bot  : ", write_nodeset("ns_bot.txt", pts, p -> p.x < 2 && p.y < 0))
println("fix  : ", write_nodeset("ns_fix.txt", pts, p -> p.x > L - 3dx))
println("points: ", length(pts), "   Horizon: ", round(3.015dx, digits=4))
