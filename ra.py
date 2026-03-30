def print_right():
        print('TEXT')
        print('TEXT')
        print('TEXT')
        print('TEXT')
        print('TEXT')
        print('TEXT')
        print('TEXT')
        print('TEXT')
        print('TEXT')
        print('TEX T')    





def triangle(s, h):
    for i in range(1, h + 1):
        spaces = " " * (h - i)
        line = s * (2 * i - 1)
        print(spaces + line)


print_right()

triangle('R', 6)