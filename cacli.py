x = int(input("Enter first number : "))
y = int(input("Enter second number : "))
oper = input("Enter operation : ")
if oper == "add" :
  print(x+y)
elif oper == "sub" or oper == "subtract" or oper == "diff" : 
  print(x-y)
elif oper == "prod" :
  print(x*y)
elif oper == "div" :
  print(x/y)
else :
  print("Invalid input")

