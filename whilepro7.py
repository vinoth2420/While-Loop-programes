#write a program to print a given number is harshad or not?
n=int(input())
dummy=n
summ=0
while dummy>0:
    rem=dummy%10
    dummy//=10
    summ+=rem
if n%summ==0:
    print('n is a harshad number')
else:
    print('n is not a harshad number')
