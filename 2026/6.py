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
    (6, """7-8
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
    ret = set()
    for y, line in enumerate(lines):
        # 1079-853,714,417,62
        line = line.strip()
        assert len(line) != 0

        fro, tos = line.split("-")
        fro = int(fro)
        tos = map(int, tos.split(","))
        for t in tos:
            ret.add((fro, t))
            ret.add((t, fro))

    return ret


def parse_lines(raw):
    # Groups.
    # groups = raw.split("\n\n")
    # Do something with the groups.

    return parse_group(raw)


def count_connections(conns):
    ret = Counter()
    for a, b in conns:
        ret[a] += 1
    return ret

def trim_edge(conns):
    counts = count_connections(conns)
    remove = set()
    keep = set()
    for k, v in counts.items():
        if v == 2 or v == 3:
            remove.add(k) # corner or edge
        elif v == 4:
            keep.add(k)
        else:
            assert False
    print("Removing: ", remove)

    ret = set()
    for a, b in conns:
        if a in remove or b in remove:
            continue
        ret.add((a, b))

    print("Trimmed: ", len(conns), len(ret))
    assert len(ret) < len(conns)
    return ret, keep


def solve(raw):
    conns = parse_lines(raw)
    print(conns)
    ret = 0

    while True:
        conns, keep = trim_edge(conns)
        if len(keep) == 1:
            return keep.pop()

    return conns[0]

if __name__ == "__main__":
    SAMPLES, REAL = get_raw_inputs(sys.argv, SAMPLES)

    for sample_expected, sample_source in SAMPLES:
        sample_solved = solve(sample_source)
        assert sample_solved == sample_expected, "Sample Result %s != %s expected" % (sample_solved, sample_expected)
        print("* SAMPLE PASS *")
    print("\n*** ALL SAMPLES PASSED ***\n")

    solved = solve(REAL)
    print("SOLUTION: ", solved)
