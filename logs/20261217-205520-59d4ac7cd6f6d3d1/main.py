import re
string = input()
key = input().strip()
words = re.findall(r"[A-Za-z0-9]+", string)
print(words.count(key.lower()))