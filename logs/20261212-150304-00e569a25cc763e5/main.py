num = list(map(int, input().split()))
result = 0
for i in range(1, len(num)):
  if num[i] > num[i-1] and num[i] > num[i+1]:
    result += num[i]
print(result)