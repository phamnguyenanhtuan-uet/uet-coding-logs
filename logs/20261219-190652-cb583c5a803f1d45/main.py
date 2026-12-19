def mang_dep(arr):
  remove = 0
  empty_dict = {}
  n = len(arr)
  for i in range(n):
    empty_dict[i] = empty_dict.get(i, 0)  + 1
    for key, value in empty_dict.items():
      if value != key:
        remove += value - key
    return remove

arr = list(map(int, input().split()))
print(mang_dep(arr))