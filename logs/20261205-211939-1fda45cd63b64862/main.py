import ast
def read_dict():
  return ast.literal_eval(input().strip())
  

d1 = read_dict()
d2 = read_dict()

result = {}
for k in sorted(set(d1) | set(d2)):
  result[k] = d1.get(k, 0) + d2.get(k, 0)
print(result)
