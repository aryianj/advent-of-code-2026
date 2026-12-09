from itertools import combinations

def get_pairs(line):
	positions = [i for i, ch in enumerate(line) if ch == '#']
	pairs = list(combinations(positions, 2))
	return pairs

def depth_check(map, index, pair):
	col1, col2 = pair
	distance = col2 - col1
	target = index + distance
	
	if (target >= len(map)) or (map[target][col1] == '.') or (map[target][col2] == '.'):
		return False
	return True	

	count, n = 0, len(map) - 1
	for row in range(n):
		for col in range(n):
			if map[row][col] == '#':
				for nextCol in range(col+1, n):
					if map[row][col] == '#': 
						distance = nextCol - col
						if map[row + distance][col] == '#' and map[row + distance][col + distance] == '#':
							count += 1 	
	return count

def is_tree(map, row, col):
	if (row < 0) or (row >= len(map)) or (col < 0) or (col >= len(map[0])):
		return False
	return map[row][col] == '#'

def square_exists(map, row, col, down, right):
	row2 = row + down
	col2 = col + right
	
	turned_down = right
	turned_right = -down
	
	row3 = row2 + turned_down
	col3 = col2 + turned_right

	row4 = row + turned_down
	col4 = col + turned_right

	if (not is_tree(map, row2, col2)) or (not is_tree(map, row3, col3)) or (not is_tree(map, row4, col4)):
		return False
	return True 

def dayThreePartOne(map) -> number:
	count = 0

	for index, line in enumerate(map):
		if line.count("#") > 1:
			all_pairs = get_pairs(line)
			for pair in all_pairs:
				if depth_check(map, index, pair):
					count += 1
	return count

def dayThreePartTwo(map) -> number:
	rotated_count = 0
	
	for row, line in enumerate(map):
		for col, ch in enumerate(line):
			if ch == '#':
				for down in range(1, len(map)):
					for right in range(len(map[0])):
						if square_exists(map, row, col, down, right):
							rotated_count += 1
	return rotated_count 

map = []
with open("/Users/charm/advent-of-code-2026/day-three/map.txt") as f:
        map = [list(line.strip()) for line in f if line.strip()]

print("*" * 23)
print("* Advent of Code 2026 *")
print("*      Day Three      *")
print("*" * 23)
print("*   Part One:", dayThreePartOne(map), "    *")
print("*   Part Two:", dayThreePartTwo(map), "   *")
print("*" * 23)
