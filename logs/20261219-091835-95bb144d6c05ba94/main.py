nums = eval(input())
result = []
dem = 0
for i in range(len(nums)):
  for j in range(i + 1, len(nums)):
    if nums[j] < nums[i]:
      dem += 1
      result.append(dem)
print(result)