num = int(input("Enter number : "))
digits = str(num)
pow = len(digits)

x = sum(int(d)**pow for d in digits)

if x == num :
 print("is Armstrog number")
else :
 print("is not Armstrong number")