print("Pyramid Shape")

print("\nBrute Force Approach")
def print_pattern(n):
    for i in range (n):
        for _ in range(n - i + 1):
            print(" ", end="")
        for _ in range (2 * i + 1):
            print("*", end="")
        print()

print_pattern(5)

print("\nBetter Approach")
def print_pattern_better(n):
    for i in range(n):
        print(" " * (n - i + 1) + "*" * (2 * i + 1))

print_pattern_better(5)