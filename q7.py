# #input TEMP and output the following Remarks:
#1 to 50 then Output ("HOT")
#51 to 100 then Output ("Too HOT")
#1 to 49 the Output ("Normal")
#Below 1 then output ("not acceptable")


temp=int(input("enter the temp"))
if temp>1:
   if temp < 50: print("normal")
   elif temp < 51: print("hot")
   elif temp < 101: print("too hot")
else: print("not acceptable")