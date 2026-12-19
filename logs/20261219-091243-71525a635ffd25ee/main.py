nums = list(map(int, input().split()))
resultlt = []
for i in range(len(nums)):
  for j in range(i + 1, len(nums)):
    if nums[j] > nums[i]:
      resultlt.append(nums[j])
print(resultlt)