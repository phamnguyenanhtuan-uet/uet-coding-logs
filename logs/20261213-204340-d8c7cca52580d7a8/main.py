def sum_scores_by_course(records):
  result = {}
  for course, score in records:
    result[course] = result.get(course, 0) + score
  return result

n = int(input())
records = []
for _ in range(n):
  course, score = input().split()
  records.append((course, int(score)))

result = sum_scores_by_course(records)
for course, total in result.items():
  print(course, total)