num = list(map(int, input().split()))
count = {'positives': 0, 'negatives': 0, 'rezos': 0}
if num > 0:
  count['positives'] + 1
if num < 0:
  count['negtives'] + 1
if num == 0:
count['rezos'] + 1
print(count)