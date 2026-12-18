num = list(map(int, input().split()))
result = 0
for i in range(len(num)-1):
  if num[i] > num[i-1] and num[i] > num[i+1]:
    result += num[i]
print(result)