def add(p,q):
    return p + q
def sub(p,q):
    return p - q
def multiply(p,q):
    return p * q
def divide(p,q):
    return p / q
print("Pease select the operation")
print("A.Addition")
print("B.Subbtraction")
print("C.Multiplication")
print("D.Division")


choice = str(input("Please enter an choice , A,B,C,D: "))
num1 = int(input("Enter number 1: "))
num2 = int(input("Enter number 2: "))
if choice == 'A' or 'a':
    print(num1 , "+" ,num2 , "=" , add(num1,num2))
elif choice == 'B' or 'b':
    print(num1 , "+" ,num2 , "=" , sub(num1,num2))
elif choice == 'C' or 'c':
    print(num1 , "+" ,num2 , "=" , multiply(num1,num2))
elif choice == 'D' or 'd':
    print(num1 , "+" ,num2 , "=" , divide(num1,num2))
elif choice == 'E' or 'd':
    print(num1 , "+" ,num2 , "=" , divide(num1,num2))
else:
    print("This is an invalid input, please redo the calculation with valid inputs")