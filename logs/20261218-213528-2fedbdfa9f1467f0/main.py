arr = list(map(int, input().split()))
X = int(input())
count = 0
for i in range(len(arr)):
  for j in range(i + 1, len(arr)):
    if arr[i] + arr[j] == X:
      count += 1
print(count)