n = list(map(int, input().split()))
k = int(input())
result = []
for i in range(len(n)):
  for j in range(len(n)):
    if i < j:
      result = (n[i] , n[j])
    if n[i] + n[j] == k:
      print(sorted(result))
  