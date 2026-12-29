def insertion_sort(arr):
    n = len(arr)
    for i in range(n - 1):
        key = arr[i]
        j = i - 1

        # shift elements
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key
        
    return arr

print(insertion_sort([1, 4, 2, 5]))