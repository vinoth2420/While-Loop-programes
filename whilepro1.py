#write a program to print the individual digits of given number?
n=int(input())
dummy=n
print('n value before loop',n)
while dummy>0:
    rem=dummy%10
    print(rem)
    dummy//=10
print('n value after loop',n)
