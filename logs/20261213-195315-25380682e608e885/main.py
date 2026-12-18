num1 = list(map(int, input().split()))
num2 = list(map(int, input().split()))
num1 = set(num1)
num2 = set(num2)


result = num1 & num2
print(list(result))