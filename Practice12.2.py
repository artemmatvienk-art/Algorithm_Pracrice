numbers = [6, 14, 7, 10, 9, 5]


count = [0] * (max(numbers) + 1)

for num in numbers:
    count[num] += 1

sorted_num = []

for i in range(len(count)):
    sorted_num.extend([i] * count[i])

print(sorted_num)
