# diamond
print("My Approach")
def print_pyramid(n):
    for i in range(n):
        print(" " * (n - i) + "*" * (2 * i - 1))
        
def print_inverted(n):
    for i in range(n, 0, -1):
        print(" " * (n - i) + "*" * (2 * i - 1))

def print_diamond(n):
    print_pyramid(n)
    print_inverted(n)

print_diamond(5)


print("\nBetter Approach")
def print_diamond_better(n):
    # pyramid
    for i in range(n):
        print(" " * (n - i - 1) + "*" * (2 * i + 1))
    # inverted
    for i in range(n - 2, -1, -1):
        print(" " * (n - i - 1) + "*" * (2 * i + 1))

print_diamond_better(5)