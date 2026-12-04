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
    (2, "?rv"),
    (5, "o??v???y"),
    (3, """rgbrgbrgbr"""),
    # (1, """???"""),
    # (1, """?a"""),
    #  (2, """?rv"""),
   (16, """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???"""),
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

        split = list(line)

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

# keep grabbing things, until what we have can be repeated across the whole thing
def repeats(inst, line):
    if len(inst) == len(line):
        return True
    for i, c in enumerate(line):
        if c == "?" or c == inst[i%len(inst)]:
            continue
        return False
    return True


def reqd(line):
    if line == ["?"] * len(line):
        return 1
    inst = []

    for c in line:
        if c != "?":
            inst.append(c)
            if repeats(inst, line):
                return len(inst)
        else:
            if len(inst) == 0:
                inst.append(c)
            else:
                assert False
                pass
            # ???a???

    assert False
    return -1

T=list("rgbrgbrgbr")
assert repeats(T[0:3], T)
assert repeats(["v", "r"], ["?", "r", "v"])

def r2(line):
    ret = len(line)
    noq = deque(line)
    while len(noq) and noq[0] == "?":
        noq.popleft()
    while len(noq) and noq[-1] == "?":
        noq.pop()
    if len(noq) == 0:
        return 1 # all ?'s
    noq = list(noq)
    print("NOQ: ", noq)
    for i in range(len(noq)):
        here = noq[i:len(noq)] + noq[0:i]
        print("HERE: ", here)
        for l in range(0, len(here)):
            print("L: ", l, list(range(l + 1, len(here))))
            for r in range(l + 1, len(here) + 1):
                inst = here[l:r]
                assert len(inst)
                print(l, r, inst)
                if repeats(inst, line):
                    ret = min(ret, len(inst))
                    print("solution: ", inst, ret)
        

    print("SOLLLLLLLL: ", line, ret)
    assert ret >= 1
    return ret


def r3(line):
    # Solution must be between 1...len(line).
    # for a solution of len 1,2,3,4,5, we would need to put things on the group with a mod from that point
    # Then somehow magically compress these.
    lens = [[]]
    # [[a,?], [?], ["a", "b", "?"]]
    return 0

def gross(line):
    colors = set(list(line)) - set(["?"])
    if len(colors) == 0:
        return 1 # all ?

    q = deque()
    for c in colors:
        q.append([c])

    while len(q):
        inst = q.popleft()
        if repeats(inst, line):
            print("Solution!: ", inst)
            return len(inst)
        else:
            for c in colors:
                q.append(inst + [c])

    assert False

def solve(raw):
    parsed = parse_lines(raw)
    print(parsed)

    ret = [gross(line) for line in parsed]
    print(ret)
    return sum(ret)

if __name__ == "__main__":
    SAMPLES, REAL = get_raw_inputs(sys.argv, SAMPLES)

    for sample_expected, sample_source in SAMPLES:
        print("SAMPLE BEGIN>>>>>>>")
        sample_solved = solve(sample_source)
        assert sample_solved == sample_expected, "Sample Result %s != %s expected" % (sample_solved, sample_expected)
        print("<<<<<<<<SAMPLE PASS")
    print("\n*** ALL SAMPLES PASSED ***\n")

    solved = solve(REAL)
    print("SOLUTION: ", solved)
