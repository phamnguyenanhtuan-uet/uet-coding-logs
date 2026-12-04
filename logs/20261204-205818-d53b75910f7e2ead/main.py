def uses_only(word: str, available: str) -> bool:
  word = word.lower()
  if word in available.lower():
    return True
  return False

def uses_all(word: str, required: str) -> bool:
    # Add your code here

word = input()
letters = input()
print(uses_only(word, letters))
print(uses_all(word, letters))