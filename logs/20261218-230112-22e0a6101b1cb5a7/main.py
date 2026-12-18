n = int(input().strip())
guests = []
for _ in range(n):
  name = input().strip()
  guests.append(name)
target = "Nemo"
if target in guests and n > 0:
  idx = guests.index(target)
  pre_idx = (idx - 1) % n
  next_idx = (idx + 1) % n
  name1 = guests[pre_idx]
  name2 = guests[next_idx]
  print(f"{name1} and {name2}")