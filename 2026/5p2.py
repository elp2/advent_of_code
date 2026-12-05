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
    (35332647, """[9] [*9] [/2] [1->9] [oct] [bksp]"""),
    # (None, ".s2.txt"),
]
######################
assert len(SAMPLES) and SAMPLES[0][0] != None, "Must enter sample value(s)"


def press(state, button):
    button = button.replace("[", "")
    button = button.replace("]", "")

    pressed = -1000000
    if "bksp" == button:
        pressed = state // 10
    elif "oct" == button:
        o = oct(state)
        pressed = int(str(o)[2:])
    elif button[0] == "*":
        mult = int(button[1:])
        pressed = state * mult
    elif button[0] == "/":
        div = int(button[1:])
        pressed = state // div
    elif "->" in button:
        a, b = button.split("->")
        state = str(state)
        state = state.replace(a, b)
        pressed = int(state)
    else:
        num = int(button)
        pressed = state * 10 + num
    if pressed > 9999:
        return state
    return pressed



def tests():
    tests = [["[9]", "[oct]", "[oct]"], ["[9]", "[oct]", "[/2]"], ["9", "9", "9", "9", "9"]]
    for t in tests:
        print(t)
        state = 0
        for b in t:
            state = press(state, b)
            print(state)
    
tests()

def solve(raw):
    buttons = raw.split(" ")
    print(buttons)

    seen = set()
    seen.add(0)

    totry = set()
    tried = set()

    for b in buttons:
        totry.add((b, 0))

    while len(totry):
        button, state = totry.pop()
        # print("BS: ", button, state, seen)
        tried.add((button, state))
        seen.add(state)
        newstate = press(state, button)

        if newstate not in seen:
            for newb in buttons:
                nextq = (newb, newstate)
                if nextq not in tried:
                    totry.add(nextq)
                    # print("TOTRY!!!", totry)


    print(sorted(seen))
    return sum(seen)

if __name__ == "__main__":
    SAMPLES, REAL = get_raw_inputs(sys.argv, SAMPLES)

    for sample_expected, sample_source in SAMPLES:
        sample_solved = solve(sample_source)
        assert sample_solved == sample_expected, "Sample Result %s != %s expected" % (sample_solved, sample_expected)
        print("* SAMPLE PASS *")
    print("\n*** ALL SAMPLES PASSED ***\n")

    solved = solve(REAL)
    print("SOLUTION: ", solved)
