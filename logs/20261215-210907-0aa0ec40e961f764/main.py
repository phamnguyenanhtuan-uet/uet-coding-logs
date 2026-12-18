n = int(input().strip())
side = input().strip()
if side == "L":
  count = (n + 1) // 2
  num = 1
  step = 2
else:
  count = n // 2
  num = 2
  step = 2
last_house = 0
first_count = 0
while first_count < count:
  if num % 13 != 0:
    last_house = num
    first_count += 1
  num += step
print(last_house)
  