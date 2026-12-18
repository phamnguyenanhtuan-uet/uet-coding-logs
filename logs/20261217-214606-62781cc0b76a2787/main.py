nums = list(map(int, input().strip().strip("[]").split(",")))
chan = []
le = []
for i in range(len(nums)):
  if nums[i] % 2 == 0:
    chan.append(nums[i])
  else:
    le.append(nums[i])
chan_tang = sorted(chan)
le_giam = sorted(le)[::-1]
print(chan_tang + le_giam)