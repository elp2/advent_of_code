from collections import defaultdict, deque, Counter
from itertools import combinations, combinations_with_replacement, permutations, product
from functools import reduce, cmp_to_key
from operator import add, mul, itemgetter, attrgetter
import os
import sys

root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, root_dir)
from aoc_elp import *

######################
SAMPLE_EXPECTED = 103
######################
assert SAMPLE_EXPECTED != None, "Must enter sample value"

def parse_group(group):
    lines = group.split("\n")
    return lines[0]
    ret = []
    for y, line in enumerate(lines):
        line = line.strip()
        assert len(line) != 0

        split = line.split(" ")

        for x, xc in enumerate(split):
            pass

        assert len(split) != 0
        ret.append(split)

    return ret


def parse_lines(raw):
    # Groups.
    # groups = raw.split("\n\n")
    # Do something with the groups.

    return parse_group(raw)

def solve(raw):
    program = parse_lines(raw)
    print(program)

    ORDERING=list("roygbv")
    MAXJUMP_ORDERING = list("rvbgyo")
    new_program = ""
    pcnt = Counter()
    for c in program:
        pcnt[c] += 1
    for c in MAXJUMP_ORDERING:
        if c in pcnt:
            new_program = new_program + c * pcnt[c]

    ret = 0

    pos = 0# ORDERING.index(program[0])
    prev = None
    for p in new_program:
        ni = ORDERING.index(p)
        if ni > pos:
            jump = ni - pos
        else:
            jump = ni - pos + len(ORDERING)
        print(prev, "->", p, ret, jump)
        ret += jump
        pos = ni
        prev = p


    return ret

if __name__ == "__main__":
    SAMPLE, REAL = get_raw_inputs(sys.argv)

    for s, SAMPLE_EXPECTED in [("vrvbvg", 33), ("groovyyoyo", 55), ("roygbvroygbvroygbv", 103)]:
        sample = solve(s)
        assert sample == SAMPLE_EXPECTED, "Sample Result %s != %s expected" % (sample, SAMPLE_EXPECTED)
    print("\n*** SAMPLE PASSED ***\n")

    solved = solve(REAL)
    print("SOLUTION: ", solved)
