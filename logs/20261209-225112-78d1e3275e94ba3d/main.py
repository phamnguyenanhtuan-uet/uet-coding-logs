import ast
d1 = ast.literal_eval(input().strip())
d2 = ast.literal_eval(input().strip())
for key, value in d2.items():
  d1[key] = d1.get(key, 0) + value
result = dict(sorted(d1.items()))
print(result)
