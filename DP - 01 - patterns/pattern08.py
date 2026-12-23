# inverted pyramid
def print_inverted(n):
    for i in range(n, 0, -1):
        print(" " * (n - i) + "*" * (2 * i - 1))

print_inverted(5)