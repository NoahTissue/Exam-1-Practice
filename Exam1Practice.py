def min_terms(n):
    count = 1
    sum = 0
    while sum < n:
        sum =+ (count ** count) / (2 * count)
        count += 1
    print(count-1)


def fixxbuxx(max):
    for i in range(max+1):
        if i % 3 == 0 and i % 5 == 0:
            print('fizzbuzz')
        elif i % 3 == 0:
            print('fizz')
            continue
        elif i % 5 == 0:
            print('buzz')
        else:
            print(i)

def print_square(side_length):
    count = 1
    while count <= side_length:
        if count == 1 or count == side_length:
            for i in range(side_length-1):
                print('*', end='')
            print('*')
            count += 1

        else:
            print('*', end='')
            print(' ' * (side_length-2), end='')
            print('*')
            count += 1

def print_pyramid(height):
    ast = height
    space = 0
    while ast > 0:
        print(' ' * space, end='')
        print('* ' * ast, end='')
        space = space + 1
        ast = ast - 1
        print()
