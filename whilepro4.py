#write a program to print a given number is palindrome or not?
n=int(input())
dummy=n
rev=0
while dummy>0:
    rem=dummy%10
    dummy//=10
    rev=rev*10+rem
if n==rev:
    print('n is a palindrom')
else:
    print('n is not a palindrom')
