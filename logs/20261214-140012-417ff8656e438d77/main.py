num = list(map(int, input().split()))
count = {}
for i in num:
  count[i] = count.get(i, 0) + 1

best_num = None
max_count = 0
for num, freq in count.items():
  if freq > max_count or freq == max_count and num < best_num:
    max_count = freq
    best_num = num
print(best_num)