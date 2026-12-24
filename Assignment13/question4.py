A = int(input("enter the number :   "))
binary = ""

while A > 0:
    digit = A % 2
    binary = str(digit) + binary
    A = A // 2

print(binary)