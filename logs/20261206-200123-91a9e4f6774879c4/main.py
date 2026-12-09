n = list(map(int, input().split()))
k = int(input())
result = []
for i in range(n):
  for j in range(n):
    if i < j:
      result = (n[i] , n[j])
    if n[i] + n[j] == k:
      print(sorted(result))
  