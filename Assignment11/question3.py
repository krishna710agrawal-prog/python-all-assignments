# write a program to take a number as input and print the sum of the digits

x = int(input("enter the number :: "))
sum = 0
while (x > 0):
    last_digit = x % 10
    sum = sum + last_digit
    x = x // 10
    
print(sum)
 