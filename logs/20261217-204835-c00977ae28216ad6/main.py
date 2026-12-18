string = input().split()
key = input()
count = 0
n = len(string)
for i in range(n):
  if string[i] == key:
    count += 1
print(count)