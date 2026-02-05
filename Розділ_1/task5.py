raw_input = input("Enter numbers separated by space: ")
arr = [int(x) for x in raw_input.split()]
n = len(arr)

for i in range(n - 1):
    for j in range(0, n - i - 1):
        if arr[j] > arr[j + 1]:
            arr[j], arr[j + 1] = arr[j + 1], arr[j]

print(f"Sorted array: {arr}")