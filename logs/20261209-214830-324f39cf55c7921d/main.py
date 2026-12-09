nums = tuple(map(int, input().split()))
k = int(input())
len_ = len(nums)
result = []
if len_ > 0:
  k %= len_
  for i in range(k, len_):
    result.append(nums[i])
  for j in range(0, k):
    result.append(nums[j])
  rotate = tuple(result)
  print(rotate)
  
  