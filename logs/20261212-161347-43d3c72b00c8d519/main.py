name = input()
sinh_nhat = input()
current_year = int(input())
birth_year = int(sinh_nhat.split("-")[2])
age = current_year - birth_year
if age < 0:
  print(f"Calculated age is negative ({age})!")
else:
  print({"name": name, "age": age})