def print_number_triangle(n):
    numm = 1
    for i in range(1, n + 1):
        for j in range(i):
            print(numm, end=" ")
            numm += 1
        print()

print_number_triangle(5)