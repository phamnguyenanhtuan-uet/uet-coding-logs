nums = list(map(int, input().split()))
k = int(input())
len_ = len(nums)
pairs = []
for i in range(len_):
  for j in range(i + 1, len_):
    if nums[i] + nums[j] == k:
      pair = (nums[i], nums[j])
      if pair not in pairs:
        pairs.append(pair)
print(sorted(pairs))