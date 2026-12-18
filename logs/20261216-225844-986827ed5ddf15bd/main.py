nums = list(map(int, input().strip("[]").replace(",", " ").split()))
n = len(nums)
max_count = 0
for i in range(n):
  count = 0
  for j in range(i+ 1, n):
    if nums[j] > nums[i]:
      count += 1
  if count > max_count:
    max_count = count
print(max_count)