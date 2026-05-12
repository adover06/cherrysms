import sys

def rush(x, y):
    if x <= 0 or y <= 0:
        print("Invalid size", file=sys.stderr)
        return

    for i in range(y):
        row = ""
        for j in range(x):
            top = (i == 0)
            bottom = (i == y - 1)
            left = (j == 0)
            right = (j == x - 1)

            if (top or bottom) and (left or right):
                row += 'o'
            elif top or bottom:
                row += '-'
            elif left or right:
                row += '|'
            else:
                row += ' '
        print(row)