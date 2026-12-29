def selection_sort(arr):
    n = len(arr)
    for i in range(n - 1):
        min_index = i

        # find smallest element
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j

        # swap only if smaller element found
        if min_index != i:
            arr[i], arr[min_index] = arr[min_index], arr[i]

    return arr

print(selection_sort([1, 4, 2, 5]))