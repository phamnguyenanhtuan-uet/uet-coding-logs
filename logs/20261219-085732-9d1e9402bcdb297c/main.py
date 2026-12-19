import ast
ds = ast.literal_eval(input())
phang = []
for con in ds:
  for i in con:
    phang.append(con)
print(phang)