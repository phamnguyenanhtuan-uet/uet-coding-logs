def hamming_distance(x, y):
  distance = 0
  while x > 0 or y > 0:
    if x % 2 != y % 2:
      distance += 1
    x //= 2
    y //= 2
  return distance
x, y = map(int, input().split())
print(hamming_distance(x, y))