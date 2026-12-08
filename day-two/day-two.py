# How far does the program go?

def dayTwoPartOne(line: str) -> int:
    waypoints = "roygbv"
    last_index, i, j, count = 0, 0, 1, 0


    while i < len(line) - 1: 
        if j == len(waypoints) - 1:
            waypoints += waypoints
        if waypoints[j:][0] == line[i]:
            count += (j - last_index)
            last_index = j
            i += 1
        j += 1
    return count

def dayTwoPartTwo(line: str) -> int:
    waypoints = "roygbv"
    sortedWaypoints = {"r": 6, "v": 5, "b": 4, "g": 3, "y": 2, "o": 1}
    out = sorted(list(line), key=lambda v: sortedWaypoints.get(v, float("inf")), reverse=True)
    count = sortedWaypoints[out[0]]

    for i in range(1, len(out)):
        ch1, ch2 = out[i], out[i-1]
        if waypoints.index(ch1) > waypoints.index(ch2):
            count += sortedWaypoints[ch1]
        else:
            count += (waypoints.index(ch1) + len(waypoints[waypoints.index(ch2):]))

    return count
            
f = open("day-two/instruction.txt")
line = f.read().strip('\n')

print("*" * 23)
print("* Advent of Code 2026 *")
print("*       Day Two       *")
print("*" * 23)
print("*   Part One:", dayTwoPartOne(line), " " * 2, "*")
print("*   Part Two:", dayTwoPartTwo(line), " " * 2, "*")

print("*" * 23)