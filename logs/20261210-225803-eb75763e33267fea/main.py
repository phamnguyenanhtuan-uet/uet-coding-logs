num1 = list(map(int,input().split()))
num2 = list(map(int,input().split()))
set1 = set(num1)
set2 = set(num2)
result = set1 & set2
print(list(result))