num = list(map(int, input().split()))
for i in range(len(num)):
  for j in range(i+1, len(num)):
    if num[i] < num[j]:
      print("Tang")
    elif num[i] > num[j]:
      print("Giam")
    else:
      print("Vo danh")
  