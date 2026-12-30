#create a module named as artihmetic which contains 4 functions as Add() sub() mul() Div()  all functions accepts two paramters as number and perform operation .write on python program which call all the functions from the arithmetic module by accepting the parameter from the user


import Arithmetic
x = int(input("enter first number :"))
y = int(input("enter second number :"))

print("Additions is ",Arithmetic.Add(x,y))
print("Substractions is ",Arithmetic.Sub(x,y))
print("Multiplication is ",Arithmetic.Mul(x,y))
print("Division  is ",Arithmetic.Div(x,y))