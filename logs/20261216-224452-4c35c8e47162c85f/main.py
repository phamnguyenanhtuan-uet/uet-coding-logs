num = list(map(int,input().split()))
X = int(input())
n = len(num)
count = 0
for a in range(n):
  for b in range(a + 1, n):
    if num[a] + num[b] == X:
      count += 1
    return count
print(count)