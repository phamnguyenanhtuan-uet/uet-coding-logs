num = list(map(int, input().split()))
for i in range(len(num)):
  for j in range(i+1, len(num)):
    if i < j:
      print("Tang")
    elif i > j:
      print("Giam")
    else:
      print("Vo danh")