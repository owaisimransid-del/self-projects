#write Python code in which input Age and output ADult (18 or more)
#output Child(1 to 17)
#output invalid age if age is less than 1

age=int(input("enter age"))
if age>0:
  if age>=18:print ("adult")
  else: print("child")
else: print("invalid")
  