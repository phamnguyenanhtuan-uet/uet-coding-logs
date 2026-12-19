arr1 = list(map(int, input().split()))
arr2 = list(map(int, input().split()))
decrease = False
if len(arr1) > 1:
  if arr1[0] > arr1[-1]:
    decrease = True
elif len(arr2) > 1:
  if arr2[0] > arr2[-1]:
    decrease = True
result = []
i = 0
j = 0
while i < len(arr1) and j < len(arr2):
  if decrease == True:
    if arr1[i] >= arr2[j]:
      result.append(arr1[i])
      i += 1
    else:
      result.append(arr2[j])
      j += 1
  else:
    if arr1[i] <= arr2[j]:
      result.append(arr1[i])
      i += 1
    else:
      result.append(arr2[j])
      j += 1
while i < len(arr1):
  result.append(arr1[i])
  i += 1
while j < len(arr2[j]):
  result.append(arr2[j])
  j += 1
print(*result)
