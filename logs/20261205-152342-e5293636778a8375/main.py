n = map(int, input().split())
tong = 0
for i in n:
  if i == n.index():
    tong += i
print(list(tong))
    