#write a program replace all the vowels with their index positions
s=input()
new=''
for ip in range(len(s)):
    if s[ip] in 'AEIOUaeiou':
        new+=str(ip)
    else:
        new+=s[ip]
print(new)
