days_in_month = [0, 31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
try:
  n = int(input())
  t = int(input())
except ValueError:
  print("invalid")
  raise SystemExit

if not (1 <= t <= 12) or not (1<= n <= days_in_month[t]):
  print("invalid")
else:
  days_of_year =sum(days_in_month[:t]) + n
  print(days_of_year)