num = list(map(int, input().split()))
count = {'positives': 0, 'negatives': 0, 'rezos': 0}
for i in num:
  if i > 0:
    count['positives'] += 1
  elif i < 0:
    count['negatives'] += 1
  else:
    count['rezos'] += 1
print(count)