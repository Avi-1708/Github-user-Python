nterms = int(input("Enter no.of terms : "))
a,b = 0,1
print("Fibo series")
for i in range(1,nterms+1) :
 print(a, end=" ")
 a,b = b, a+b
 i=i+1
 