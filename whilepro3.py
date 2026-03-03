#write a program to print reverse a given number without using tyep casting?
n=int(input())
dummy=n
rev=0
while dummy>0:
    rem=dummy%10
    dummy//=10
    rev=rev*10+rem
print(rev)
