num1 = list(map(int, input().split()))
try:
  num2 = list(map(int, input().split()))
except:
  num2 = []
set_num1 = set(num1)
set_num2 = set(num2)
result = set_num1 & set_num2
print(sorted(result))