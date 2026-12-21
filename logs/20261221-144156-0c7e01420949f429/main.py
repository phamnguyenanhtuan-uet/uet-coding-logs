cau = input().split()
tap = []
for key in cau:
  tap.append(key)
for i in range(len(tap)):
  for j in range(i+1, len(tap)):
    if len[i] > len[j]:
      tap[i], tap[j] = tap[j], tap[i]
print(tap)