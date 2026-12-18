import re
string = input()
key = input().strip()
word = re.findall(r"[A-Za-z0-9]+", string)
k = re.findall(r"[A-Za-z0-9]+", key)
count = 0
for i in range(len(word) - len(k) + 1):
  if word[i:i + len(k)] == k:
    count += 1
print(count)