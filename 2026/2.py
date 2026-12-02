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
    (11, ".s.txt"),
    (30, "vbgyor"),
]
######################
print(SAMPLES[0][0])
assert len(SAMPLES) > 0 and SAMPLES[0][0] != None, "Must enter sample value(s)"

def parse_group(group):
    lines = group.split("\n")
    return lines[0]


def parse_lines(raw):
    # Groups.
    # groups = raw.split("\n\n")
    # Do something with the groups.

    return parse_group(raw)


def solve(raw):
    program = parse_lines(raw)
    print(program)

    ORDERING=list("roygbv")

    ret = 0

    pos = 0# ORDERING.index(program[0])
    prev = None
    for p in program:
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
    SAMPLES, REAL = get_raw_inputs(sys.argv, SAMPLES)

    for sample_expected, sample_source in SAMPLES:
        sample_solved = solve(sample_source)
        assert sample_solved == sample_expected, "Sample Result %s != %s expected" % (sample, sample_expected)
    print("\n*** SAMPLE PASSED ***\n")

    solved = solve(REAL)
    print("SOLUTION: ", solved)
