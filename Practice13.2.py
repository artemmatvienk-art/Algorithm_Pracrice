numbers = [13, 6, 6, 23, 40, 1, 3, 15]
target = 6

def binary_search_left(arr, target):
    left = 0
    right = len(arr)

    while left < right:
        mid = (left + right) // 2

        if arr[mid] < target:
            left = mid + 1
        else:
            right = mid

    return left

def binary_search_right(arr, target):
    left = 0
    right = len(arr)

    while left < right:
        mid = (left + right) // 2

        if arr[mid] <= target:
            left = mid + 1
        else:
            right = mid

    return left

count = binary_search_right(numbers, target) - binary_search_left(numbers, target)

print("repeated numbers:", count)
