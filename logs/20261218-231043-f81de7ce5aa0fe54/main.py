num = list(map(int, input().strip().strip("[]").replace(",", " ").split()))
chan = []
le = []
for i in range(len(num)):
  if num[i] % 2 == 0:
    chan.append(num[i])
  else:
    le.append([num[i]])
chan_tang = sorted(chan)
le_giam = sorted(le)[::-1]
print(chan_tang + le_giam)