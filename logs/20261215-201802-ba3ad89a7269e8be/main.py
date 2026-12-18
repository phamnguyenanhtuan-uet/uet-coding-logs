def process_scores(data):
  average = 0
  higher_av_score = []
  for pairs in data:
    name, score = pairs.split():
    average += sum(score) / len(data)
    if name[score] > average:
      higher_av_score.append(name):
      
      
  
    return

data = eval(input())
print(process_scores(data))