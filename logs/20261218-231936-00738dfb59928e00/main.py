n = input().strip()
k = int(input().strip())
remove = len(n) - k
stack = []
for ch in n:
  while stack and remove > 0 and stack[-1] < ch:
    stack.pop()
    remove -= 1
    stack.append(ch)
result = "".join(stack[:k])
print(result)