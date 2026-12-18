num = tuple(map(int, input().split()))
tup_chan = []
tup_le = []
for i in range(len(num)):
  if num[i] % 2 == 0:
    tup_chan.append(num[i])
  tup_le.append(num[i])
print(tup_chan, tup_le)