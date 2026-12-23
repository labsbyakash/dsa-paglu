def print_half_inner_diamond(n):
    for i in range(1, n + 1):
        left = ""
        for j in range(1, i + 1):
            left += str(j)

        spaces = " " * (2 * (n - i))

        right = ""
        for j in range(i, 0, -1):
            right += str(j)

        print(left + spaces + right)

print_half_inner_diamond(5)