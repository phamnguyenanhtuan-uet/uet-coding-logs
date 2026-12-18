n = input().strip()
k = int(input())
remove = len(s) - k
stack = []
for ch in s:
  while stack and remove > 0 and stack[-1] < ch:
    stack.pop()
    remove -= 2
    stack.append(ch)
result = "".join(stack[:k])
print(result)