def print_number_square(n):
    size = 2 * n - 1
    
    for i in range(size):
        for j in range(size):
            # Find the distance to each of the four edges
            top = i
            left = j
            bottom = (size - 1) - i
            right = (size - 1) - j
            
            # The value is n minus the closest edge distance
            value = n - min(top, left, bottom, right)
            print(value, end=" ")
        print()  # Move to the next line after each row

# Example usage
n = 4
print_number_square(n)
