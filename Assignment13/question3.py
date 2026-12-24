# write a program to take a number as input and check whether it is perfect number or not

# A = int(input("enter the number :  "))
# factors = []

# for i in range(1,A+1):
#     if(A % i ==0):
#         if(i != A):
#             factors.append(i)
# addition = sum(factors)

# if A == addition:
#     print("perfect number")
# else:
#     print("not a perfect number ")

        
# ALternative to the upper code
A = int(input("enter the number :  "))
addition = 0
for i in range(1,A):
    if A % i ==0:
        addition = addition + i

if A == addition:
    print("proper number")
else:
    print("not a proper number ")