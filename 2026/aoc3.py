from utils import input_file, print_results

with input_file(3) as f:
    grids = f.read().split("\n\n")


type Point = tuple[int, int]


def solve(grid: str):
    inp = grid.splitlines()
    tree_locations = [
        (row, col)
        for row in range(len(inp))
        for col in range(len(inp[row]))
        if inp[row][col] == "#"
    ]
    lookup = set(tree_locations)

    def forms_square(a: Point, b: Point, *, gridded: bool = False) -> bool:
        ar, ac = a
        br, bc = b
        rdiff = br - ar
        cdiff = bc - ac

        bottom_l = (ar + cdiff, ac - rdiff)
        bottom_r = (br + cdiff, bc - rdiff)

        contained = bottom_l in lookup and bottom_r in lookup
        # print(a, b, bottom_l, bottom_r, contained)
        if gridded:
            return contained and (rdiff == 0 or rdiff == 0)
        return contained

    p1 = 0
    p2 = 0
    for l, loc in enumerate(tree_locations):
        for nloc in tree_locations[l+1:]:
            if forms_square(loc, nloc, gridded=True):
                p1 += 1
            if forms_square(loc, nloc):
                p2 += 1

    # p1 only counts the top edge, but p2 counts the "top" edge and the "left" edge of any square
    print_results(p1, p2 // 2)

if len(grids) > 1:
    for grid in grids:
        print(grid)
        solve(grid)
        print()
else:
    solve(grids[0])
