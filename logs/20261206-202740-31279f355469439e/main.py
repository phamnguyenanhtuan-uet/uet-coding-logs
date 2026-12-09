n =list(map(int, input().split()))
count = {}
for i in n:
  count[i] = count.get(i, 0) + 1
best_n = None
max_count = 0
for n, frequent in count.items():
  if frequent > max_count or frequent == max_count and n < best_n:
    max_count = frequent
    best_n = n
print(best_n)
    
  