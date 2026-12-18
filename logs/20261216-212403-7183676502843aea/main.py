def count_occurrences(arr: list, x: int):
  count = 0
  for i in range(len(arr)):
    if arr[i] == x:
      count += 1
  return count
print(count_occurrences(arr, x))