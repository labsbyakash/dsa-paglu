def print_hollow_diamond(n):
    for i in range(n):
        stars = "*" * (n - i)
        spaces = " " * (2 * i)
        print(stars + spaces + stars)

    for i in range(1, n + 1):
        stars = "*" * i
        spaces = " " * (2 * (n - i))
        print(stars + spaces + stars)


print_hollow_diamond(5)