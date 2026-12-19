nums = eval(input())
m = int(input())
best = 0
for i in range(len(nums)):
  tong = 0
  for j in range(i+1, len(nums)):
    tong = (tong + nums[j]) % m
    if tong > best:
      best = tong
print(best)
    