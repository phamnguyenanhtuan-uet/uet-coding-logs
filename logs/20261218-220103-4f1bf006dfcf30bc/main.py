nums = list(map(int, input().strip().strip("[]").replace(",", " ").split()))
n = len(nums)
dp = [1] * n 
for i in range(n):
  for j in range(i):
    if nums[j] < nums[i] and dp[j] + 1 > dp[i]:
      dp[i] = dp[j] + 1
if n == 0:
  print(0)
else:
  print(max(dp))  