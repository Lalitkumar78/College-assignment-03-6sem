#Q3. Write a python program to check whether a given no is Armstrong or not.
num = int(input("Enter number: "))
temp = num
order = len(str(num))
sum = 0

while temp > 0:
    digit = temp % 10
    sum += digit ** order
    temp //= 10

if sum == num:
    print("Armstrong Number")
else:
    print("Not Armstrong Number")