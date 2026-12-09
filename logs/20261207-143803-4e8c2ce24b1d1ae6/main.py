# Write your code here
nums = list(map(int, input().split()))
k = int(input())
pairs = []
for i in range(len(nums)):
  for j in range(i+1, len(nums)):
    if nums[i] + nums[j] == k:
      pair = (nums[i], nums[j])
      if pair not in pairs:
        pairs.append(pair)
pairs.sorted()
print(pairs)
    