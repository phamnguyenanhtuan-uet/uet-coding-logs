nums = map(int, input().split())
results = []
current = 0
for i in nums:
  current += i
  results.append(current)
print(results)