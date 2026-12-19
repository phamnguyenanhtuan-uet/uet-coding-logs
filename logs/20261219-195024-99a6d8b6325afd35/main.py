import ast
def majority_element(arr):
  if not arr:
    return "not found"
  candidate = None
  count = 0
  for i in arr:
    if count == 0:
      candidate = i
      count = 1
    elif i == candidate:
      count += 1
    else:
      count -= 1
  frequent = 0
  for i in arr:
    if i == candidate:
      frequent += 1
  if frequent > len(arr) // 2:
    return candidate
  return "not found"
arr = ast.literal_eval(input().strip())
print(majority_element(arr))