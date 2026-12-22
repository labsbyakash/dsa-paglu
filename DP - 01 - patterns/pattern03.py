print("Brute Force Approach")
def print_pattern(n):
    for i in range(2, n + 2):
        for j in range(1, i):
            print(j, end='')
        print()

print_pattern(5)

print("\nBetter Approach")
def print_pattern_better(n):
    for i in range(1, n + 1):
        print(*range(1, i + 1), sep='')

print_pattern_better(5)