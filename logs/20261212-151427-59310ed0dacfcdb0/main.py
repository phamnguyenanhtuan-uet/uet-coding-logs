def sum_scores_by_course(records):
  result = []
  for course, score in records:
    if course not in result:
      result.add(course)
      result[course] = score
  return result

records = tuple(input().split())
    