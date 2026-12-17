# pdmesh.jl – minimal 2D point-cloud generator for PeriLab ("Text File" input)
# Peridynamics seminar, Hochschule Magdeburg-Stendal
#
# include("pdmesh.jl") and call the functions below. Units are up to you – use one
# consistent system (here: mm, N, MPa, s, t/mm^3).

"""
    grid2d(Lx, Ly, dx; t=1.0, block=(x, y) -> 1)

Regular grid of `round(Lx/dx) × round(Ly/dx)` points, cell centres at
`((i-0.5)dx, (j-0.5)dx)`. Returns a vector of named tuples (x, y, block, volume).
`t` is the thickness, volume = dx^2 * t. `block(x, y)` returns the block id.
"""
function grid2d(Lx, Ly, dx; t=1.0, block=(x, y) -> 1)
    nx, ny = round(Int, Lx / dx), round(Int, Ly / dx)
    pts = NamedTuple{(:x, :y, :block, :volume),Tuple{Float64,Float64,Int,Float64}}[]
    for j in 1:ny, i in 1:nx
        x, y = (i - 0.5) * dx, (j - 0.5) * dx
        push!(pts, (x=x, y=y, block=block(x, y), volume=dx^2 * t))
    end
    return pts
end

"""
    write_mesh(file, pts)

Writes the PeriLab text mesh: header `x y block_id volume`, one point per line.
The line number (1, 2, …) is the global id used in node sets.
"""
function write_mesh(file, pts)
    open(file, "w") do io
        println(io, "header: x y block_id volume")
        for p in pts
            println(io, p.x, " ", p.y, " ", p.block, " ", p.volume)
        end
    end
end

"""
    write_nodeset(file, pts, select)

Writes all ids `k` with `select(pts[k]) == true` as PeriLab node set file.
"""
function write_nodeset(file, pts, select)
    ids = [k for (k, p) in enumerate(pts) if select(p)]
    open(file, "w") do io
        println(io, "header: global_id")
        foreach(k -> println(io, k), ids)
    end
    return length(ids)
end

"""
    count_neighbours(pts, delta)

Number of neighbours per point within the horizon `delta` (brute force, for checks).
"""
function count_neighbours(pts, delta)
    n = zeros(Int, length(pts))
    for i in eachindex(pts), j in eachindex(pts)
        i == j && continue
        d = hypot(pts[i].x - pts[j].x, pts[i].y - pts[j].y)
        d <= delta && (n[i] += 1)
    end
    return n
end
