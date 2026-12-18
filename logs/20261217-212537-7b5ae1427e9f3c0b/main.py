n = int(input())
nums = list(map(int, input().split()))
target = 7
position = []
for i in range(len(nums) -1, -1, -1):
  if nums[i] == target:
    position.append(nums.index(i))
if len(position) > 0:
  print(" ".join(positions))
else:
  print("Not found")
    
  