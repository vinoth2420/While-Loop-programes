s=input()
new=''
ip=1
up=1
while ip<len(s):
    new+=s[ip]
    ip+=up
    up+=1
print(new)
