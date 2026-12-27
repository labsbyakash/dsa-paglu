def print_inverted_alphabet(n):
    for i in range(n):
        for j in range(n - 1 - i, n):
            letter = chr(ord('A') + j)
            print(letter, end=" ")
        print()  # new line after each row

print_inverted_alphabet(5)