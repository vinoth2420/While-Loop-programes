#while inside while loop case1
i=1
while i<6:
    j=1
    while j<6:
        print(i,j)
        j+=1
    i+=1

#while inside while lopp case2
i=1
while i<6:
    j=1
    while j<6:
        print(i,j)
        if j==3:
            break
        j+=1
    i+=1

#while inside while loop case3
i=1
while i<6:
    j=1
    while j<6:
        print(i,j)
        if i==3:
            break
        j+=1
    i+=1

#while inside while loop case4
i=1
while i<6:
    if i==3:
        break
    j=1
    while j<6:
        print(i,j)
        j+=1
    i+=1

#while inside while loop case5
i=1
while i<6:
    j=1
    while j<6:
        print(i,j)
        j+=1
    if i==3:
        break
    i+=1

#while inside while  loop case6
i=1
while i<6:
    if j==3:
        break
    j=1
    while j<6:
        print(i,j)
        j+=1
    i+=1

#while inside while loop case7
i=1
while i<6:
    while j<6:
        print(i,j)
        j+=1
    if j==5:
        break
    i+=1

