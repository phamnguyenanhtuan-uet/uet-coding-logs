nums = list(map(int, input().strip().strip("[]").replace(",", " ").split()))
n = len(nums)
count = [1] * n
max_count = 0
for i in range(n):
  for j in range(i):
    if nums[j] < nums[i]:
      count[i] = max(count[i], count[j] + 1)
  if count[i] > max_count:
    max_count = count[i]
print(max_count)
 