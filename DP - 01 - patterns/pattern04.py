print("Brute Force Approach")
def print_pattern(n):
    for i in range (1, n + 1):
        for _ in range(i):
            print(i, end="")
        print()

print_pattern(5)

print("\nBetter Approach")
def print_patter_better(n):
    for i in range(1, n + 1):
        print(str(i) * i)

print_patter_better(5)