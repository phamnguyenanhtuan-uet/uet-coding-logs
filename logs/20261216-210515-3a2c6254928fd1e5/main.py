def binary_search(arr, left, right, target):
  while left <= right:
    mid = left + (right - left) // 2
    if arr[mid] == target:
      return mid
    elif arr[mid] < target:
      left = mid + 1
    else:
      right = mid - 1
  return -1

arr = list(map(int, input().split()))
target = int(input())
print(binary_search(arr, 0, len(arr) - 1, target))