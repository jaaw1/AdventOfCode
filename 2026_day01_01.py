with open('2026_day01_data.txt', 'r') as f:
    Lines = [line.strip() for line in f]


with open('2026_day01_test.txt', 'r') as f:
    Test_lines = [line.strip() for line in f]


container = []
for line in Lines:
#for line in Test_lines:
    container.append(int(line))


#print(container)

uniques = list(dict.fromkeys(container))

#print(uniques)

container.sort(reverse=True)

#print(container)

finals = []

for x in range(len(uniques)):
    count_items = 0
    for y in range(len(container)):
        if uniques[x] == container[y]:
            count_items += 1
    finals.append((uniques[x], count_items))

print(finals)

finals.sort(reverse=True, key=lambda x: x[1])
print(finals)

print(finals[0][0]*finals[1][0]*finals[2][0])

