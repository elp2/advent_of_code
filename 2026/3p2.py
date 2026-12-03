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
    (1, """.#...
....#
.....
#....
...#."""),
(1, """..#..
.....
#...#
.....
..#.."""),
    (1, """...#.
           .#...
           ....#
           ..#.."""),
    (1, """.#...
           ...#.
           #....
           ..#.."""),
    (1, """.#.
#.#
.#."""),
    (1, """#.#
...
#.#"""),
(6, """#..#..#
.......
.......
#..#..#
.......
.......
#..#..#"""),
(6, """..#....
....#..
.#....#
...#...
#....#.
..#....
....#.."""),
(5, """#.###
.##.#
##.##
.#.#.
.##.#"""),
(6, """###
###
###"""),
    (196, """#######
#######
#######
#######
#######
#######
#######"""),
]
######################
assert len(SAMPLES) and SAMPLES[0][0] != None, "Must enter sample value(s)"

def parse_group(group):
    lines = group.split("\n")
    retset = set()
    retlines = []

    for y, line in enumerate(lines):
        rl = []
        line = line.strip()
        assert len(line) != 0

        split = list(line)

        for x, xc in enumerate(split):
            if xc == "#":
                retset.add((x, y))
                rl.append(x)

        retlines.append(rl)

    return retset, retlines, len(line), len(retlines)


def parse_lines(raw):
    # Groups.
    # groups = raw.split("\n\n")
    # Do something with the groups.

    return parse_group(raw)


def solve(raw):
    retset, retlines, w, h = parse_lines(raw)
    print(retset, retlines)

    ret = 0

    for p1 in retset:
        x, y = p1
        for p2 in retset:
            nx, ny = p2
            if p2 == p1 or ny < y or nx < x:
                continue
            dx = nx - x
            dy = ny - y
            if dy == 0:
                p3, p4 = (x, y + dx), (x + dx, y + dx) 
                if p3 in retset and p4 in retset:
                    print("dy==0 ", dx, dy, p1, p2, p3, p4)
                    ret += 1
            else:
                if dx == 0:
                    continue
                if dx > 0:
                    assert p2[1] > p1[1]
                    p3 = (x - dy, y + dx)
                    p4 = (p3[0] + dx, p3[1] + dy)
                else:
                    p4 = (x + dy, y - dx)
                    p3 = (p4[0] + dx, p4[1] + dy)
                if p3 in retset and p4 in retset:
                    print("dx, dy: ", dx, dy, p1, p2, p3, p4)
                    ret += 1
                else:
                    print("!: ", p1, p2, p3, p4)
    return ret


if __name__ == "__main__":
    SAMPLES, REAL = get_raw_inputs(sys.argv, SAMPLES)

    for i, (sample_expected, sample_source) in enumerate(SAMPLES):
        sample_solved = solve(sample_source)
        assert sample_solved == sample_expected, "Sample Result %s != %s expected" % (sample_solved, sample_expected)
        # print(sample_solved == sample_expected)
        print(i, "case pass")
    print("\n*** SAMPLE PASSED ***\n")

    solved = solve(REAL)
    print("SOLUTION: ", solved)
