import sys

def rush(x, y):
    if x <= 0 or y <= 0:
        print("Invalid size", file=sys.stderr)
        return

    if x == 1 or y == 1:
        for i in range(y):
            print('B' * x)
        return

    for i in range(y):
        row = ""
        for j in range(x):
            top = (i == 0)
            bottom = (i == y - 1)
            left = (j == 0)
            right = (j == x - 1)

            if top and left:
                row += 'A'
            elif top and right:
                row += 'C'
            elif bottom and left:
                row += 'C'
            elif bottom and right:
                row += 'A'
            elif top or bottom:
                row += 'B'
            elif left or right:
                row += 'B'
            else:
                row += ' '
        print(row)
