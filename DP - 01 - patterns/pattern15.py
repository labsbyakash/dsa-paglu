def print_inverted_alphabet(n):
    for i in range(n + 1, 0, -1):
        for j in range(i):
            print(chr(ord('A') + j), end="")
        print()

print_inverted_alphabet(5)