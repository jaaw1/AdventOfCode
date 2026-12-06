with open('2026_day02_data.txt', 'r') as f:
    data = f.read()


def count_distance(route):
    pattern = ['r', 'o', 'y', 'g', 'b', 'v']
    distance = 0
    #Initial position in pattern is 0. x is the attribute to store that value
    x = 0

    for i in range(len(route)):

        while True:
            x += 1
            if x > 5:
                x = 0

            distance += 1

            if pattern[x] == route[i]:
                break

    print(distance)


A = 'roygbv'
B = 'vbgyor'
C = 'vvvvvv'

count_distance(A)
count_distance(B)
count_distance(C)

count_distance(data)





