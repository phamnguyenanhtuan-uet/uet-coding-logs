def process_scores(data):
  higher_av_score = []
  for name, score in data:
    if name[score] > average:
      average = sum(score) / len(data)
      higher_av_score.append(name)
      
      
  
    return

data = eval(input())
print(process_scores(data))