N, M = map(int, input().split())
a = list(map(int, input().split()))
result = []
for i in range(N - M + 1):
  if i not in result:
    result.append(min(a[i:i+M]))
print(*result)
