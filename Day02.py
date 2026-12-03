# Open file with puzzle input
txt = list(open("src/Day02.txt","r").read().strip())

# Initial position
pos = 0

# Created pattern of all possible starts
path = ["roygbv", "oygbvr", "ygbvro", "gbvroy", "bvroyg", "vroygb"]
curr = 'r'

# Sorted puzzle input to achieve furtherest distance
order = {char: idx for idx, char in enumerate('rvbgyo')}
best_txt = sorted(txt, key=order.get)

# Switch between txt and best_txt based on puzzle part
for next_pos in txt:
    if curr == next_pos:
        pos += 6
        curr = next_pos
    else:
        # Find current pattern based on starting position
        curr_path = [p for p in path if p[0] == curr]
        curr = next_pos

        # Find how many steps to take to next waypoint
        step = curr_path[0].find(next_pos)
        pos += step

print(pos)