def process_scores(data): 
  higher_av_score = []
  average = sum(score for name, score in data) / len(data)
  for name, score in data:
    if score > average:
      higher_av_score.append(name)
  return(round(average, 1), sorted(higher_av_score))
data = eval(input())
print(process_scores(data))