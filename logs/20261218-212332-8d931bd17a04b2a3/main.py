def appear_most(nums):
  frequent = {}
  for i in nums:
    if i in frequent:
      frequent[i] += 1
    else:
      frequent[i] = 1
  best_value = None
  max_count = 0
  for value, count in frequent.items():
    if count > max_count:
      max_count = count
      best_value = value
  return best_value, max_count
nums = list(map(int, input().split()))
value, count = appear_most(nums)
print(f"{value} xuat hien nhieu nhat, som nhat, {count} lan")