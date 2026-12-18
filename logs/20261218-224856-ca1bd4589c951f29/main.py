token = []
while True:
  try:
    line = input()
  except EOFError:
    break
  for i in line.split():
    token.append(int(i))
n = token[0]
if n == len(token) - 1:
  nums = token[1:]
else:
  nums = token
target = 7
position = []
for i in range(len(nums) - 1, -1, -1):
  if nums[i] == target:
    position.append(str(i))
if len(position) > 0:
  print(" ".join(position))
else:
  print("Not found")