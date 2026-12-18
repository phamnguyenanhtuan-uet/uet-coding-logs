def process_scores(data):
  if not data:
    return (0.0, [])
  average = sum(score for name, score in data) / len(data)
  higher_av_score = []
  for name, score in data:
    if score >= average:
      higher_av_score.append(name)
  return(round(average, 2), sorted(higher_av_score))

data = eval(input())
print(process_scores(data))
