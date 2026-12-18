num = list(map(int, input().split()))
k = int(input())
lengh = len(num)
pairs = []
for i in range(lengh):
  for j in range(i+1, lengh):
    if num[i] + num[j] == k:
      p