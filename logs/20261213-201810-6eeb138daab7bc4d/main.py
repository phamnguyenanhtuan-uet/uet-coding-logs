num = list(map(int, input().split()))
Tang = False
Giam = False
Vo danh = False
for i in range(len(num)):
  for j in range(i+1, len(num)):
    if num[i] < num[j]:
      return Tang
    elif num[i] > num[j]:
      return Giam
    else:
      return Vo danh
print(Tang)
print(Giam)
print(Vo danh)