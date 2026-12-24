# write a program which accepts a number and print count of digits in that number

a = int(input("enter the number :"))
count = 0
if a == 0:
    print(1)
else:

    while (a>0):
        new_no = a // 10
        count = count + 1
        a = new_no

    print(count)


# using len() function

y = (input("enter the number::"))

print(len(y))
