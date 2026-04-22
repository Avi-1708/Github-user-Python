sen = input("enter sentence")
vow = "aeiouAEIOU"
ctr=0
for char in sen :
 if char in vow : 
  ctr=+1
print ("no.of vowels ", ctr)