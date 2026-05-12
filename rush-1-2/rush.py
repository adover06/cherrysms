import sys

def rush(x, y):
    if x <= 0 or y <= 0:
        print("Invalid size", file=sys.stderr)
        return

    if x == 1 or y == 1:
        for i in range(y):
            print('*' * x)
        return

    for i in range(y):
        row = ""
        for j in range(x):
            top = (i == 0)
            bottom = (i == y - 1)
            left = (j == 0)
            right = (j == x - 1)

            if top and left:
                row += '/'
            elif top and right:
                row += '\\'
            elif bottom and left:
                row += '\\'
            elif bottom and right:
                row += '/'
            elif top or bottom:
                row += '*'
            elif left or right:
                row += '*'
            else:
                row += ' '
        print(row)
# rush(5, 3)
# rush(5, 1)
# rush(1, 1)
# rush(1, 5)
# rush(4,4)
