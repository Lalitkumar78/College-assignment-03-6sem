#Q2. Write a python program to check whether a given string is palindrome or not.
s = input("Enter string: ")

if s == s[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")