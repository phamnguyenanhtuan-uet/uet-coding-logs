nums = eval(input())
result = []
for i in range(len(nums)):
  dem = 0
  for j in range(i + 1, len(nums)):
    if nums[j] < nums[i]:
      dem += 1
      result.append(dem)
print(result)