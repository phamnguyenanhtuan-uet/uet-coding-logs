def get_text(pair):
  return pair[0]
  
labels = ["A", "B", "C", "D"]
items = []

for label in labels:
  text = input().strip()
  items.append((text, label))

items.sort(key = get_text)

result = []
for pair in items:
  label = pair[1]
  result.append(result)

output = " ".join(result)
print(output)