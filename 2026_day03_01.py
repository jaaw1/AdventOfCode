with open('2026_day03_data.txt', 'r') as f:
    Lines = [line.strip() for line in f]

with open('2026_day03_test.txt', 'r') as f:
    Test_lines = [line.strip() for line in f]


#for line in Lines:
#    print(line[0])

print(len(Lines), len(Lines[0]))

"""HUOM! 
Voiko tämän rekursion rakentaa niin, että palautuu koordinaatit kaikista neliöistä?
VOI! : List of lists
Mutta myös: lue alla!!!!!


MUTTA TÄRKEIN:
Alku niin, että iteroidaan alaspäin. Jokainen # ei triggeröi, vaan täytyy olla vähitään kaksi samassa sarakkeessa.
- Testiin pelkästään mitat näiden kahden välimatkan mukaisesti, koska sivut ovat yhtä pitkiä
- esim: jos ero 2 ruutua, testaa onko molempien oikealla puolella 2 ruudun päässä # 

IDEA:
1. listaa sarakkeen kaikki # (lista indexeistä)
2. iteroi jokainen #-pari siinä sarakkeessa ja testaa onko niiden välimatkan päässä kummankin kohdalla oikealla puolen #
3. Jos totta SQUARES += 1


"""

"""
def test_down(forest, tree_x, tree_y):
    squares = []
    for y in range(tree_y, len(forest)):
        if forest[y, tree_x] == '#':
            square = test_left(forest, x, rgafrgargr tee tää toisin)


def test_right(forest, tree_x, tree_y):
    squares = []
    for x in range(tree_x, len(forest)):
        if forest[tree_y][x] == '#':
            square = test_down(forest, x, tree_y)


def test_if_square(forest, tree_x):
    squares = []
    for y in range(len(forest[tree_x])):
        if forest[y][0] == '#':
            square = test_right(forest)




def test_test(forest):
    for i in range(len(forest[0])):
        print(i, forest[i][0])

test_if_square(Lines, 1, 2)

test_test(Test_lines)
"""

#MUUTEN HYV* mutt X ja Y nyt väärin tsekkaan tulos!...
def count_squares(forest):
    counter = 0
    #print(range(len(forest[0]) -1))
    #print(range(len(forest) - 1))
    for y in range(len(forest[0])):
        column = []
        for x in range(len(forest)):
            #print(x, y, forest[x][y])
            if forest[x][y] == '#':
                column.append(y)
                print('# y x :', y, x)

        if len(column) > 1:
            print(column)
            input()
            first = column[0]
            for i in range(1, len(column)):
                side = column[i] - first
                second = column[i]
                print('i', i)
                print("first, second", first, second)
                print("length: ", side)
                if x + side <= len(forest[0]):
                    if forest[first + side] == '#':
                        print('first pair', y, x, first + side)
                        if forest[second + side] == '#':
                            print('second par ', y, x)
                            counter += 1
                first = column[i]
        print(column)
    print(counter)

#count_squares(Test_lines)


def new_count(forest):
    count = 0

    for x in range(len(forest[0])):
        column = []
        for y in range(len(forest)):
            if forest[y][x] == '#':
                column.append(y)
                #print(y, x, forest[y][x])
        #print("X: ", x, column)
        if len(column) > 1:
            print(column)

            for i in range(len(column) -1):
                first = column[i]
                #print("first", first, "x: ", x)
                for j in range(i+1, len(column)):
                    second = column[j]
                    #print("second: ", second, column[j], column)
                    side_length = second - first
                    #print("side: ", side_length, "x: ", x)
                    #input()
                    print(x + side_length, " < ", len(forest[0]))
                    print("LINE 125", "i", i, "j", j, "x", x, "y", y, len(forest[0]), x + side_length <= len(forest[0]))
                    if x + side_length <= len(forest[0]):
                        print("LINE 126", x + side_length, x, side_length, first, len(forest[0]))
                        if forest[x + side_length][first] == '#':
                            if forest[x + side_length][second] == '#':
                                count += 1
                            else:
                                print(" LINE 130 forest[second][x + side_length]", forest[second][x + side_length])
                                #input()
                        else:
                            print("LINE 133 forest[first][x + side_length]", forest[first][x + side_length])
                            #input()
                    else:
                        print("LINE 136x + side_length < len(forest[0])", x + side_length <= len(forest[0]))
                        print("side_length: ", side_length, "x", x, "len(forest[0]", len(forest[0]))
                        #input()

    print("COUNT: ", count)


new_count(Test_lines)