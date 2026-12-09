n = map(int, input().split())
seen = set()
result =[]
for i in n:
  if i not in n:
    seen.add(i)
    result.append(i)
  print(result)
    