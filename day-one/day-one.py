# Multiply three most common IDs together

from collections import defaultdict

def dayOne() -> list:
    ids = defaultdict(int)

    with open("day-one/object-ids.txt") as f:
        for line in f:
            ids[int(line.strip('\n'))] += 1

    ids_most = {k: v for k, v in sorted(ids.items(), key=lambda item: item[1])}
    ids_least = {k: v for k, v in sorted(ids.items(), key=lambda item: item[1], reverse=True)}

    idm1, idm2, idm3 = ids_most.popitem(), ids_most.popitem(), ids_most.popitem()
    idl1, idl2, idl3 = ids_least.popitem(), ids_least.popitem(), ids_least.popitem()
    
    return [idm1[0] * idm2[0] * idm3[0], idl1[0] * idl2[0] * idl3[0]]

one, two = dayOne()

print("*" * 23)
print("* Advent of Code 2026 *")
print("*       Day One       *")
print("*" * 23)
print("* Part One:", one, "*")
print("* Part Two:", two, "*")
print("*" * 23)
