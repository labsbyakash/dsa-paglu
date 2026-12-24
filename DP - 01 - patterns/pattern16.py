def print_alphabet_triangle(n):
    for i in range(n):
        for j in range(i + 1):
            print(chr(ord('A') + i), end='')
        print()

print_alphabet_triangle(5)