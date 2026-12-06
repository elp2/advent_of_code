from collections import defaultdict, deque, Counter
from itertools import combinations, combinations_with_replacement, permutations, product
from functools import reduce, cmp_to_key
from operator import add, mul, itemgetter, attrgetter
import os
# from parse import parse
import sys

root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, root_dir)
from aoc_elp import *

######################
SAMPLES = [
    ((12,22), """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""),
    # (None, ".s.txt"),
    # (None, ".s2.txt"),
]
######################
assert len(SAMPLES) and SAMPLES[0][0] != None, "Must enter sample value(s)"

def parse_group(group):
    lines = group.split("\n")
    ret = defaultdict(lambda: [])
    for y, line in enumerate(lines):
        # 1079-853,714,417,62
        line = line.strip()
        assert len(line) != 0

        fro, tos = line.split("-")
        fro = int(fro)
        tos = map(int, tos.split(","))
        for t in tos:
            ret[fro].append(t)
            ret[t].append(fro)

    return ret


def parse_lines(raw):
    # Groups.
    # groups = raw.split("\n\n")
    # Do something with the groups.

    return parse_group(raw)


def count_connections(conns):
    ret = Counter()
    for a, b in conns.items():
        ret[a] = len(b)
    return ret

def trim_edge(conns):
    counts = count_connections(conns)
    remove = set()
    keep = set()
    corners = set()
    edges = set()
    for k, v in counts.items():
        if v == 2 or v == 3:
            if v == 2:
                corners.add(k)
            else:
                edges.add(k)
            remove.add(k) # corner or edge
        elif v == 4:
            keep.add(k)
        else:
            assert False
    print("Removing: ", remove)

    ret = set()
    for a, b in conns.items():
        if a in remove or b in remove:
            continue
        ret[a].append(b)
        ret[b].append(a)

    print("Trimmed: ", len(conns), len(ret))
    assert len(ret) < len(conns)
    return ret, keep

def get_grid(conns):
    counts = count_connections(conns)
    remove = set()
    keep = set()
    corners = set()
    edges_and_corners = set()
    for k, v in counts.items():
        if v == 2 or v == 3:
            if v == 2:
                edges_and_corners.add(k)
                corners.add(k)
            else:
                edges_and_corners.add(k)
            remove.add(k) # corner or edge
        elif v == 4:
            keep.add(k)
        else:
            assert False


    grid = dict()
    corners = list(corners)
    sorted(corners)
    upperleft = corners[0]
    grid[upperleft] = (0, 0)
    q = deque()

    arr = list(conns[upperleft])
    sorted(arr)
    onezero = arr[0]
    q.append(onezero)

    print("Upperleft: ", upperleft, " nextedge: ", onezero)
# 4--9--2
# |  |  |
# 1--6--5
# |  |  |
# 3--8--7
    next_in_row = onezero
    while next_in_row != None:
        print("Next in row: ", next_in_row)
        for adj in conns[next_in_row]:
            print("adj: ", adj)
            if adj in grid:
                adjx, adjy = grid[adj]
                grid[next_in_row] = (adjx + 1, adjy)
        if len(conns[next_in_row]) == 2: # next corner
            break
        new_next_in_row = None
        for id in conns[next_in_row]:
            if id in grid:
                continue
            if id not in edges_and_corners:
                continue
            assert new_next_in_row == None
            new_next_in_row = id
        assert new_next_in_row != None
        next_in_row = new_next_in_row
    print(grid)
    width = len(grid)

    y = 0
    while True:
        prev_upper_left = None
        for id in grid:
            if grid[id] == (0, y):
                prev_upper_left = id
                break

        y += 1
        if len(conns[prev_upper_left]) == 2 and y > 1:
            assert y == width
            return grid, width, width

        # prev upper left has one connection which is on edges_corners
        leftmost = None
        for adj in conns[prev_upper_left]:
            if adj in grid:
                continue
            if adj in edges_and_corners:
                leftmost = adj
        print("Leftmost: ", leftmost)
        grid[leftmost] = (0, y)
        print(grid)
        prev = leftmost

        saw_two = True
        while saw_two:
            saw_two = False
            for b in conns[prev]:
                if b in grid:
                    continue
                adjgrid = sum(c in grid for c in conns[b])
                if adjgrid == 2:
                    px, py = grid[prev]
                    grid[b] = (px + 1, py)
                    print(grid)
                    prev = b
                    saw_two = True
                    break
        
    
    


def solve(raw, ids_at, solve_id):
    conns = parse_lines(raw)
    # print(conns)
    ret = 0
    grid, width, height = get_grid(conns)


    def transform(x, y, fh, fv, r, sx = 0, sy = 0):
        if fh:
            x = width - x - 1
        if fv:
            y = height - y - 1

        while r > 0:
            x = height - 1 - y
            y = x
            r -= 1
        return x + sx, y + sy



    # we need to flip/ rotate, then translate for one of the spots. Whatever successfully maps the other two is our answer.
    for flip_horizontal in [True, False]:
        for flip_vertical in [True, False]:
            for rotate in [0, 1, 2, 3]:
                print("trying: ", flip_horizontal, flip_vertical, rotate)
                id, (ix, iy) = ids_at[0]
                gx, gy = grid[id]
                tx, ty = transform(gx, gy, flip_horizontal, flip_vertical, rotate)
                sx = ix - tx
                sy = iy - ty

                matched = 0
                for (id, (ix, iy)) in ids_at:
                    gx, gy = grid[id]
                    tx, ty = transform(gx, gy, flip_horizontal, flip_vertical, rotate, sx, sy)
                    print("expected: ", (ix, iy), " transformed: ", (tx, ty))
                    if (ix, iy) == (tx, ty):
                        matched += 1


                if matched == len(ids_at):
                    gx, gy = grid[solve_id]
                    return transform(gx, gy, flip_horizontal, flip_vertical, rotate, sx, sy)




    return None

if __name__ == "__main__":
    SAMPLES, REAL = get_raw_inputs(sys.argv, SAMPLES)

    for sample_expected, sample_source in SAMPLES:
        sample_solved = solve(sample_source, [(1, (11,20)), (2, (10,22)), (3, (12,20))], 7)
        assert sample_solved == sample_expected, "Sample Result %s != %s expected" % (sample_solved, sample_expected)
        print("* SAMPLE PASS *")
    print("\n*** ALL SAMPLES PASSED ***\n")

    

    solved = solve(REAL, [(1,(47,30)), (2,(29,59)), (3,(56,35))], 2026)
    print("SOLUTION: ", solved)
