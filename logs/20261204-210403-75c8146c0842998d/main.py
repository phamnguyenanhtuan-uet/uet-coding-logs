def uses_only(word: str, allowed: str):
  allowed_set = set(allowed.lower())
  return all(ch in allowed_set for ch in word.lower())

def uses_all(word: str, required_letters: str):
  word_set = set(word.lower())
  return all(ch in word_set for ch in required_letters.lower())

def check_word(word: str, allowed: str, required):
  w = word.lower()
  req = required.lower()
  if len(w) < 4 :
    return False
  if req not in w:
    return False
  return uses_only(w, allowed)

def word_score(word: str, allowed: str, required:str):
  if not check_word(word, allowed, required):
    return 0

  w = word.lower()
  score = 1 if len(w) == 4 else len(w)

  if uses_all(w, allowed):
    score += 7

  return score

def main():
  allowed = input().strip()
  required = input().strip()
  n = int(input().strip())

  total = 0
  for _ in range(n):
    word = input().strip()
    pts = word_score(word, allowed, required)
    total += pts
    print(f"{word} {pts}")
  
  print(f"Total: {total}")

if __name__ == "__main__":
  main()
                  