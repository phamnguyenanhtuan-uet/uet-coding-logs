def appear_most(arr):
  best_value = arr[0]
  max_count = 0
  for i in arr:
    count = 0
    for item in arr:
      if item == i:
        count += 1
    if count > max_count:
      max_count = count
      best_value = i
  return best_value, max_count

arr = list(map(int, input().split()))
value, count = appear_most(arr)
print(f"{value} xuat hien nhieu nhat, som nhat, {count} lan")