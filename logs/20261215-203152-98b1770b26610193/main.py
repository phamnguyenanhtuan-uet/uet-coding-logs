def process_scores(data): 
  higher_av_score = []
  for name, score in data:
    average = sum(score) / len(data)
    if score > average:
      higher_av_score.append(name)
  return(round(average, 1), sorted(higher_av_score))
data = eval(input())
print(process_scores(data))