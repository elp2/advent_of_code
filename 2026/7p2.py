from collections import defaultdict, deque, Counter
from itertools import combinations, combinations_with_replacement, permutations, product
from functools import reduce, cmp_to_key
from operator import add, mul, itemgetter, attrgetter
import os
# from parse import parse
import sys
from z3 import *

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


def solve2(raw, target):
    instructions = parse_lines(raw)
    print(instructions)

    ret = 0

    pos = dict()
    prev_size = None

    while True:
        next_pass = []
        froms = dict()
        betweensies = set()
        paths = defaultdict(lambda: [])
        for action, payload in instructions:
            if action == "AT":
                name, (x, y) = payload
                pos[name] = (x, y)
            elif action == "FROM":
                fro, name, (dx, dy) = payload
                froms[(fro, name)] = (dx, dy)
                froms[(name, fro)] = (-dx, -dy)
                paths[name].append(fro)
                paths[fro].append(name)

                if fro in pos:
                    x, y = pos[fro]
                    pos[name] = (x + dx, y + dy)
                elif name in pos:
                    x, y = pos[name]
                    pos[fro] = (x - dx, y - dy)
                else:
                    next_pass.append((action, payload))
            elif action == "BETWEEN":
                name, b1, b2 = payload
                if b1 in pos and b2 in pos:
                    cx, cy = pos[b1]
                    dx, dy = pos[b2]
                    pos[name] = (int((cx + dx) / 2), int((cy + dy) / 2))
                    paths[name].append(b1)
                    paths[name].append(b2)
                    paths[b1].append(name)
                    paths[b1].append(b2)
                    paths[b2].append(name)
                    paths[b2].append(b1)
                else:
                    next_pass.append((action, payload))

        print("Dunzo: ", len(next_pass))
        if target in pos:
            return pos[target]
        if len(instructions) == len(next_pass):
            print("STUCK!")
            q = deque([k for k in pos.keys()])            
            visiteds = set(list(q))
            while len(q):
                at = q.popleft()
                if at == "X":
                    print("X")
                else:
                    for n in paths[at]:
                        if n not in visiteds:
                            visiteds.add(n)
                            q.append(n)
            

            assert False
        instructions = next_pass


    return ret


def solve(raw, target):    
    instructions = parse_lines(raw)
    v = {}
    s = Solver()

    def _x(name):
        return v[name + "_x"]
    def _y(name):
        return v[name + "_y"]
    
    def varify(var):
        if var + "_x" in v:
            return 
        v[var + "_x"] = Real(var + "_x")
        v[var + "_y"] = Real(var + "_y")


    for action, payload in instructions:
        if action == "AT":
            name, (x, y) = payload
            varify(name)

            s.add(_x(name) == x)
            s.add(_y(name) == y)

        elif action == "FROM":
            fro, name, (dx, dy) = payload
            varify(name)
            varify(fro)

            s.add(_x(fro) + dx == _x(name))
            s.add(_y(fro) + dy == _y(name))
        elif action == "BETWEEN":
            name, b1, b2 = payload
            varify(name)
            varify(b1)
            varify(b2)
            # (b1 + b2) / 2 = name - b1
            s.add(_x(name) * 2 == _x(b1) + _x(b2))
            s.add(_y(name) * 2 == _y(b1) + _y(b2))

    result = s.check()
    if result == sat:
        print("YAY!")
        m = s.model()
        return (m.eval(_x(target)).as_long(), m.eval(_y(target)).as_long())
    else:
        assert False


if __name__ == "__main__":
    SAMPLES, REAL = get_raw_inputs(sys.argv, SAMPLES)

    for sample_expected, sample_source in SAMPLES:
        sample_solved = solve(sample_source, "SHOVEL")
        assert sample_solved == sample_expected, "Sample Result %s != %s expected" % (sample_solved, sample_expected)
        print("* SAMPLE PASS *")
    print("\n*** ALL SAMPLES PASSED ***\n")

    assert solve(REAL, "SHOVEL") == (18890, 14567)


    solved = solve(REAL, "X")
    print("SOLUTION: ", solved)
