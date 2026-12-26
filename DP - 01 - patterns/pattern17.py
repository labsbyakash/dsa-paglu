def print_alpha_pyramid(n):
    for i in range(n + 1):
        spaces = " " * (n - i)

        left = "".join(chr(65 + j) for j in range(i))

        right = left[-2::-1]

        print(spaces + left + right)

print_alpha_pyramid(5)