n = map(int, input().split())
k = int(input())
result = 0
for x in n:
  if len(x) == k:
    result += x
print(result)