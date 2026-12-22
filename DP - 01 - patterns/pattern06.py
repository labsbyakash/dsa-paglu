print("Better Approach")
def print_pattern(n):
    for i in range (n, 0, -1 ):
        print(*range(i, 0, -1))

print_pattern(5)