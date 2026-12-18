n = int(input())
nums = map(int, input().split())
result = []
for _ in nums:
  if 7 in nums:
    result.append(nums.index(7))
  else:
    print("Not found")
print(result)
    
  