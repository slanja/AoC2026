def min_instances(src):
    return min(set(src), key=src.count)

def max_instances(src):
    return max(set(src), key=src.count)

# Open file with puzzle input
txt = open("src/Day01.txt","r").read().splitlines()

output = 1

for i in range(3):
    # Switch between max and min, based on puzzle part
    freq = max_instances(txt)
    output *= int(freq)

    # Remove all frequent instances to find new ones
    while freq in txt:
        txt.remove(freq)

print(output)