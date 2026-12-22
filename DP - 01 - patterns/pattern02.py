print("Brute Force Approach:")
# approach 1
def print_pattern(n):
    num = 1
    for i in range(n):
        print(("* " * num), end='')
        num = num + 1
        print()

print_pattern(5)

print("\nBetter Approach:")
def print_pattern_better(n):
    for i in range(1, n + 1):
        print("* " * i)

print_pattern_better(5)