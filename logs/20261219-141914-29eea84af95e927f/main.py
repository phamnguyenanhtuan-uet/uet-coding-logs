def get_text(pair):
  return pair[0].lower()
  
labels = ["A", "B", "C", "D"]
items = []

for label in labels:
  text = input().strip()
  pair = (text, label)
  items.append(pair)

items.sort(key = get_text)

result = []
for pair in items:
  label = pair[1]
  result.append(label)

output = " ".join(result)
print(output)