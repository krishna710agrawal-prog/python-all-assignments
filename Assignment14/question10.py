# write a lambda function which accepts three number and returns the largest

A = int(input("enter the first number :"))
B= int(input("enter the second number :"))
C= int(input("enter the third number :"))

greatest = lambda A,B,C: A if(A>B and A>C) else B if (B>A and B>C) else C

print("THE GREATEST AMONG THE THREEE IS : ",greatest(A,B,C))