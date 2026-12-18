string = input().split()
key = input()
count = 0
n = len(string)
for item in string:
  if item == key:
    count += 1
print(count)