nums = list(map(int, input().strip().strip("[]").replace(",", " ")))
n = len(nums)
count = 0
for i in range(n):
  if nums[i] < num[i + 1]:
    count += 1
  else:
    count = 0
print(count)