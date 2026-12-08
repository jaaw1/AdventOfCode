with open('2026_day02_data.txt', 'r') as f:
    data = f.read()

A = 'roygbv'
B = 'vbgyor'
C = 'vvvvvv'
D = 'obyrooorvy'
original_pattern = ['r', 'o', 'y', 'g', 'b', 'v']


def count_all_but_one(route, x):
    amount = route.count(x) - 1
    return amount * 6


def count_all_of_first_one(route, x):
    amount = route.count(x)
    return amount * 6


def longest_switch(pattern, left, x):
    a = pattern.index(x)
    b = 1
    longest = ('', 0)

    while True:
        distance = 5
        if pattern[a - 1] in left:
            longest = (pattern[a - b], distance)
            left.remove(pattern[a - b])

            break
        else:
            b += 1
            print("b: ", b)
            JATKA TÄTÄ

    return longest


def get_all_the_letters(route, pattern):
    order = []

    for i in range(len(route)):
        if len(order) < 6:
            if route[i] not in order:
                #print(f'{route[i]} not in {order}')
                order.append(route[i])
            else:
                if route[i] == 'y':
                    print(f'{route[i]} is in {order}')
                pass
        else:
            break

    left = []

    for j in range(len(pattern)):
        if pattern[j] in order:
            left.append(pattern[j])

    return left


def if_first_one_is_not_r(pattern, order):
    pass


def count_distance(route):
    pattern = ['r', 'o', 'y', 'g', 'b', 'v']
    distance = 0
    #Initial position in pattern is 0. x is the attribute to store that value
    x = 0
    longest = ('r', 6)

    left = get_all_the_letters(route, pattern)
    if left[0] != 'r':
        longest = longest_switch(pattern, left, left[0])
        distance += longest[1]
        count_all_but_one(route, longest[0])
    else:
        distance += count_all_of_first_one(route, 'r')

    while len(left) > 0:
        next = longest_switch(pattern, left, 1)
        #JATKA TÄSTÄ: miten tuosta ylempää selviää, mikä on seuraava? vai selviääkö?


#print(get_all_the_letters(D))


def count_the_distance(route):
    pattern = ['r', 'v', 'b', 'g', 'y', 'o']
    #This order maximizes the switch length from a letter to another
    distance = 0
    # Initial position in pattern is 0. x is the attribute to store that value
    x = 0
    longest = ('r', 6)

    left = get_all_the_letters(route, pattern)

    """if left[0] is not 'r':
        longest = longest_switch(pattern, left, left[0])
        distance += longest[1]
        count_all_but_one(route, longest[0])"""

    print("left", left)
    color = left[0]
    switch_distance = 6
    while len(left) > 0:

        print("line 106", color)
        amount = route.count(color)
        distance += amount*switch_distance
        color = longest_switch(pattern, left, left[0])

#count_the_distance(data)


left = get_all_the_letters(data, original_pattern)


print("left :", left)


def count_all_the_switches(left, pattern):
    distance = 0
    start = left[0]
    left.remove(start)

    print("start: ", start)

    counter = 0
    while True:
        counter += 1
        print("Counter: ", counter)
        switch = longest_switch(pattern, left, start)
        start = switch[0]
        print("switch[0]: ", switch[0])
        distance += switch[1]
        #left.remove("v")
        print("left: ", left)
        #left.remove(str(switch[0]))
        if len(left) < 1:
            #distance += switch[1]
            print("STOP", left, start, switch)
            print("DISTANCE: ", distance)
            break

count_all_the_switches(left, original_pattern)

