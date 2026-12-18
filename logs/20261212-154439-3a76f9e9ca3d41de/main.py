def sum_scores_by_course(records):
  result = {}
  for course, score in records:
    result[course] = result.get(course, 0) + score
  return result

n = int(input())
records = []
for _ in range(n):
  course, score = input().split()
  records.append((course, float(score)))
res = sum_scores_by_course(records)
for course, total in res.items():
  if total == int(total):
    total = int(total)
  print(course, total)


    