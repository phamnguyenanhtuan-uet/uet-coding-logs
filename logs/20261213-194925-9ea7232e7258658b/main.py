num = tuple(map(int, input().split()))
tup_chan = []
tup_le = []
for i in num:
  if i % 2 == 0:
    tup_chan.append(i)
  else:
    tup_le.append(i)
tup_chan = tuple(tup_chan)
tup_le = tuple(tup_le)
print(tup_chan)
print(tup_le)