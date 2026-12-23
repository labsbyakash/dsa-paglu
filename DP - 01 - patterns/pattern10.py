def print_half_diamond(n):
    for i in range(1, n + 1):
        print("* " * i)
    for i in range(n, 0, -1):
        print("* " * i)


print_half_diamond(5)