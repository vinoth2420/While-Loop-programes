#write a program to print the sum of individual digits of given number?
n=int(input())
dummy=n
summ=0
while dummy>0:
    rem=dummy%10
    summ+=rem
    dummy//=10
print(summ)

