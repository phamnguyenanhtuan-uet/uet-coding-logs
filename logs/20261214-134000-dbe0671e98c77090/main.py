num = list(map(int, input().split()))
k = int(input())
lengh = len(num)
pairs = []
for i in range(lengh):
  for j in range(i+1, lengh):
    if num[i] + num[j] == k:
      pair = (num[i], num[j])
      if pair not in pairs:
        pairs.append(pair)
print(tuple(sorted(pairs)))
        