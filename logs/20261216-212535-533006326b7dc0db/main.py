def count_occurrences(arr: list, x: int):
  count = 0
  for i in range(len(arr)):
    if arr[i] == x:
      count += 1
  return count
arr = list(map(int, input().split()))
x = int(input())
print(count_occurrences(arr, x))