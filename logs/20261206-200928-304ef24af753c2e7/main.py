n = list(map(int, input().split()))
k = int(input())
results = []
for i in range(len(n)):
  for j in range(i + 1, len(n)):
    if n[i] + n[j] == k:
      result = (n[i] , n[j])
      if result not in results:
        results.append(result)
    
results.sort()
print(results)

  