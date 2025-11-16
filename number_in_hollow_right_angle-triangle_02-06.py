n = int(input())
for i in range(1,n+1):
    k=n
    if(i == 1):
        print((n-i)*' '+str(i))
    elif(i == n):
        for j in range(1,n+1):
            print(str(k),end=' ')
            k-=1
        print()
    else:
        spaces = (n-i)*' '
        middleSpaces = 2 *(i-1)*' '
        print(spaces+str(i)+''+middleSpaces+str(1))
        k-=1
    
    