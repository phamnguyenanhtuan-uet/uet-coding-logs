days_in_month = [0, 31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
n, t = map(int, input().split())
if t < 1 or t > 12:
  print("invalid")
else:
  tong = 0
  for i in range(1, t):
    tong += days_in_month[i]
  tong += n
  print(tong)