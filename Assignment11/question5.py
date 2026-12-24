# write a program to take an input and check whether the number is palindrome or not

a = int(input("enter the number : "))
original = a
reverse = 0
while (a > 0):
    digit = a % 10
    reverse = (reverse * 10) + digit
    a = a // 10

if ( original == reverse ):
    print("Palindrome")
else:
    print(" Not Palindrome ")