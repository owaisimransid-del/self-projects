#write python code in which input 10 numbers and 
#output how many numbers are positive (pos=pos+1)

possum=0
for count in range (10):
  num=int(input("enter your number"))
  if num>0: 
    possum=possum+1
print ("amount of pos numbers",possum)

