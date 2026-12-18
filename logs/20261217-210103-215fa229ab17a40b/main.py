import re
string = input()
key = input().strip()
words = re.findall(r"[A-Za-z0-9]+", string)
k = re.findall(r"[A-Za-z0-9]+", key)
count = 0
for i in range(len(words) - len(k) + 1):
  if words[i:i + len(k)] == k:
    count += 1
print(words.count(key))