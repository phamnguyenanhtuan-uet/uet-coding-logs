num = list(map(int, input().split()))
tang = True
giam = False
for i in range(len(num)):
  for j in range(i+1, len(num)):
    if num[i] <= num[j]:
      giam = False
    if num[i] >= num[j]:
      tang = False
if tang:
  print("Tang")
elif giam:
  print("Giam")
else:
  print("Vo danh")
      