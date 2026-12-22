print("helloSaiii(25331A05O2)")
a=int(input("enter the number upto which the operation must occur: "))
cntEven=0
cntOdd=0
for i in range(1,a+1):
    if i%2==0:
        cntEven+=1
    else:
        cntOdd+=1
print("no of even is: ",cntEven)
print("no of odd is: ",cntOdd)
