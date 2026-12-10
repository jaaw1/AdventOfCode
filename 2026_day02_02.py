with open('2026_day02_data.txt', 'r') as f:
    data = f.read()

prioritized_pattern = ['r', 'v', 'b', 'g', 'y', 'o']


def switch(left):
    pattern = ['r', 'v', 'b', 'g', 'y', 'o']

    total = 0

    start = 0

    for i in range(len(left)):
        distance = 6

        steps = 0

        for j in range(start, len(pattern)):

            if pattern[j] == left[i]:
                total += (distance - steps)

                start = j - 1

            steps += 1

        start += 1

    return total


def get_unique_letters(route):
    unique = list(set(route))
    return unique


def organize_uniques(uniques, pattern):
    organized = []

    for item in pattern:
        if item in uniques:
            organized.append(item)

    return organized


def the_main_calculation(route, pattern):
    unique = get_unique_letters(route)
    left = organize_uniques(unique, pattern)
    switch_steps = switch(left)

    six_steps = 0

    for i in range(len(left)):
        six_steps += (route.count(left[i]) - 1)

    return (six_steps * 6) + switch_steps


print(the_main_calculation(data, prioritized_pattern))
