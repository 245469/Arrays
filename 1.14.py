def bubble_sort(arr):
    n = len(arr)

    for i in range(n):
        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                # zamiana miejscami
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

    return arr


if __name__ == "__main__":
    numbers = [5, 2, 9, 1, 5, 6]
    print("Before sorting:", numbers)
    sorted_numbers = bubble_sort(numbers)
    print("After sorting:", sorted_numbers)