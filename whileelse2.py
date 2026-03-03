#replace the string character to another charater
s=input()
ip=0
new=''
while ip<len(s):
    if s[ip]=='s':
        new+='&'
        ip+=1
    elif s[ip]=='n':
        new+='@@'
        ip+=2
    elif s[ip]=='i':
        new+='###'
        ip+=3
    else:
        new+=s[ip]
        ip+=1
print(new)

