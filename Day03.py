txt = open("src/Day03.txt","r").read().splitlines()

gap = 1
squares = 0

while gap < len(txt):
    for i in range(len(txt)):
        for j in range(len(txt[i])):
            # Check is tree is planted in square scheme using gap
            if (i + gap < len(txt) and j + gap < len(txt)) and (
                    txt[i][j] == "#" and
                    txt[i][j+gap] == "#" and
                    txt[i+gap][j] == "#" and
                    txt[i+gap][j+gap] == "#"
                ):
                squares += 1

    gap += 1

print(squares)