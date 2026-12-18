nums = list(map(int, input().split()))
chan = []
le = []
for i in range(len(nums)):
  if nums[i] % 2 == 0:
    chan.append(nums[i])
  else:
    le.append(nums[i])
print(chan)
print(le)
  