num = list(map(int, input().split()))
Tang = False
Giam = False
for i in range(len(num) - 1):
  if num[i] < num[i+1]:
    Tang = True
  if num[i] > num[i+1]:
    Giam = True
if Tang:
  print("Tang")
elif Giam:
  print("Giam")
else:
  print("Vo danh")