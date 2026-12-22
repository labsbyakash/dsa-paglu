print("Brute Force Approach:")
# approach 1
def print_pattern(n):
    for _ in range(n):
        for _ in range(n):
            print("* ", end="")
        print()

print_pattern(5)

print("Better Approach:")
# approach 2 (better)
def print_pattern_better(n):
    print(("* " * n + "\n") * n)

print_pattern_better(5)