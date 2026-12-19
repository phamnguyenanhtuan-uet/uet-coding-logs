def mang_dep(arr):
  empty_dict = {}
  for i in range(arr):
    empty_dict[i] = empty_dict.get(i, 0)  + 1
  remove = 0
  for key, value in empty_dict.items():
    if key == value:
      remove += value
    elif value > key:
      remove += value - key
     elif value < key:
       remove += value
  return remove

arr = list(map(int, input().split()))
print(mang_dep(arr))