n = map(int, input().split())
k = int(input())
result = 0
for x in n:
  if len(str(x)) == k:
    result += x
print(result)