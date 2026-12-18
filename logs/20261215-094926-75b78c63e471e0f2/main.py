a, b, c = map(int, input().split())
if a+b < c or a+c < b or b+c < a and > 0 and b > 0 and c > 0:
  print("Khong phai tam giac")
elif a == b == c:
  print("Tam giac deu")
elif a == b or a == c or b == c:
  print("Tam giac can")
else:
  print("Tam giac thuong")