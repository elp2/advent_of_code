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
    ((10185,13797), """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B"""),
    # (None, ".s2.txt"),
]
######################
assert len(SAMPLES) and SAMPLES[0][0] != None, "Must enter sample value(s)"

def parse_group(group):
    lines = group.split("\n")
    ret = []
    for y, line in enumerate(lines):
        line = line.strip()
        assert len(line) != 0
            
        split = line.split(" ")
        name = split[0]
        if "is at" in line:
            at = split[-1]
            x, y = at.split(",")
            x = int(x)
            y = int(y)
            ret.append(("AT", (name, (x, y))))
        elif "from" in line:
            fro = split[-1]
            pos = split[2]
            x, y = map(int, pos.split(","))
            ret.append(("FROM", (fro, name, (x, y))))
        elif "between" in line:
            b1 = split[3]
            b2 = split[5]
            ret.append(("BETWEEN", (name, b1, b2)))
        else:
            assert False
        
    return ret


def parse_lines(raw):
    # Groups.
    # groups = raw.split("\n\n")
    # Do something with the groups.

    return parse_group(raw)


def solve(raw):
    instructions = parse_lines(raw)
    print(instructions)

    ret = 0

    pos = dict()

    while True:
        next_pass = []
        for action, payload in instructions:
            if action == "AT":
                name, (x, y) = payload
                pos[name] = (x, y)
            elif action == "FROM":
                fro, name, (dx, dy) = payload
                if fro in pos:
                    x, y = pos[fro]
                    pos[name] = (x + dx, y + dy)
                else:
                    next_pass.append((action, payload))
            elif action == "BETWEEN":
                name, b1, b2 = payload
                if b1 in pos and b2 in pos:
                    cx, cy = pos[b1]
                    dx, dy = pos[b2]
                    pos[name] = ((cx + dx) / 2, (cy + dy) / 2)
                else:
                    next_pass.append((action, payload))

        print("Dunzo: ", len(next_pass))
        if "SHOVEL" in pos:
            return pos["SHOVEL"]
        payload = next_pass

    return ret

if __name__ == "__main__":
    SAMPLES, REAL = get_raw_inputs(sys.argv, SAMPLES)

    for sample_expected, sample_source in SAMPLES:
        sample_solved = solve(sample_source)
        assert sample_solved == sample_expected, "Sample Result %s != %s expected" % (sample_solved, sample_expected)
        print("* SAMPLE PASS *")
    print("\n*** ALL SAMPLES PASSED ***\n")

    solved = solve(REAL)
    print("SOLUTION: ", solved)
