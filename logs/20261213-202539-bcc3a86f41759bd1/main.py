num = list(map(int, input().split()))
Tang = True
Giam = True
for i in range(len(num) - 1):
  if num[i] >= num[i+1]:
    Tang = False
  if num[i] <= num[i+1]:
    Giam = False
if Tang:
  print("Tang")
elif Giam:
  print("Giam")
else:
  print("Vo danh")