n = int(input())
nums = map(int, input().split())
result = []
for _ in nums:
  if 7 not in nums:
    print("a")
  else:
    result.append(nums.index(7))
print(result)
    
  