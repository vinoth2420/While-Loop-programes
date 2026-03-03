#write a program to print a given number is disarium or not?
n=int(input())
dummy=n
summ=0
power=len(str(n))
while dummy>0:
    rem=dummy%10
    dummy//=10
    summ+=rem**power
    power-=1
if n==summ:
    print('n is a disarium')
else:
    print('n is not a disarium')
