# write a program which accepts a number and print the reverse of that number

No = int(input("Enter the Number to reverse : "))
rev = 0

while (No > 0):
    last_digit = No % 10
    rev = (rev * 10)+ last_digit
    No = No // 10

print(rev)