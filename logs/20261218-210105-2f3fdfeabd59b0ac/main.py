def buble_sort(nums):
  n = len(nums)
  arrange = []
  for i in range(n):
    swapped = False
    for j in range(n - 1 - i):
      if nums[j] > nums[j + 1]:
        num[j], nums[j + 1] = nums[j + 1], nums[j]
        swapped = True
    if not swapped:
      break
nums = list(map(int, input().split()))
print(nums)