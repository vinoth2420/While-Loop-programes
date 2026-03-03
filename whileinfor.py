#while inside for loop case1
for i in range(1,6):
    j=1
    while j<6:
        print(i,j)
        j+=1

#while inside for loop case2
for i in range(1,6):
    j=1
    while j<6:
        print(i,j)
        if j==3:
            break
        j+=1

#while inside for loop case3
for i in range(1,6):
    j=1
    while j<6:
        print(i,j)
        if i==3:
            break
        j+=1

#while inside for loop case4
for i in range(1,6):
    if i==3:
        break
    j=1
    while j<6:
        print(i,j)
        j+=1

#while inside for loop case5
for i  in range(1,6):
    j=1
    while j<6:
        print(i,j)
        j+=1
    if i==3:
        break

#while inside for loop case6
for i in range(1,6):
    if j==3:
        break
    j=1
    while j<6:
        print(i,j)
        j+=1

#while inside for loop case7
for i in range(1,6):
    while j<6:
        print(i,j)
        j+=1
    if j==5:
        break

