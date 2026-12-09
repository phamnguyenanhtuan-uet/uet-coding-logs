nums = list(map(int, input().split()))
count = {}
for i in nums:
  count[i] = count.get(i, 0) + 1

best_num = None
max_count = 0
for num, frequent in count.items():
  if frequent > max_count or frequent == max_count and num < best_num:
    max_count = frequent
    best_num = num
print(best_num)