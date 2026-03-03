#write a program to print a given number is armstrong or not?
n=int(input())
dummy=n
summ=0
l=len(str(n))
while dummy>0:
    rem=dummy%10
    dummy//=10
    summ+=rem**l
if n==summ:
    print('n is a armstrong')
else:
    print('n is not a armstrong')

#anothe way    
#write a program to print a given number is armstrong or not?
n=int(input())
dummy1=n
dummy2=n
summ=0
l=0
while dummy1>0:
    dummy1//=10
    l+=1
while dummy2>0:
    rem=dummy2%10
    dummy2//=10
    summ+=rem**l
if n==summ:
    print('n is a armstrong')
else:
    print('n is not a armstrong')

