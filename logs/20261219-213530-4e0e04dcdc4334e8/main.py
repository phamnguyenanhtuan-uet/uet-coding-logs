n = map(int, input().split())
k = int(input())
result = 0
for i in n:
  if len(str(i)) == k:
    result += i
print(result)
