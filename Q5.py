#Q5. Write a python program to calculate sum of all digits in a given integer.
num = int(input("Enter number: "))
sum = 0

while num > 0:
    sum += num % 10
    num //= 10

print("Sum of digits:", sum)