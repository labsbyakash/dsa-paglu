def print_continous_triangle(n):
    for i in range(n):
        for j in range(i + 1):
            if ((j + i) % 2 == 0):
                print(1, end=" ")
            else:
                print(0, end=" ")
        print()

print_continous_triangle(5)