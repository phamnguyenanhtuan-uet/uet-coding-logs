num1 = list(map(int,input().split()))
num2 = list(map(int,input().split()))
set1 = set(num1)
set2 = set(num2)
seen = set()
result =[]
for i in (num1):
  if i in set2 and i not in seen:
    seen.add(i)
    result.append(i)
  else:
    result = []


print(result)