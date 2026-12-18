n = int(input())
if len(n) != 1:
  print("Not found")
else:
  nums = list(map(int, input().split()))
  target = 7
  position = []
  for i in range(len(nums) -1, -1, -1):
    if nums[i] == target:
      position.append(str(i))

  if len(position) > 0:
    print(" ".join(position))
  else:
    print("Not found")
    
  