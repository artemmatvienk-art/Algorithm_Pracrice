numbers = [13, 6, 5, 23, 40, 1, 3, 15]
target = 13

left = 0
right = len(numbers) - 1

while left <= right:
    num = (left + right) // 2

    if numbers[num] == target:
        print("element found:", num)
        break
    elif numbers[num] < target:
        left = num + 1
    else:
        right = num - 1
else:
    print("element not found")
    