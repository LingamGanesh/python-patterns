n = int(input())
for i in range(1,n+1):
    k = n
    for j in range(1,n+1):
        if(i==1 or i == n or j == 1 or j ==n):
            print(str(k),end=' ')
        else:
            print(' ',end=' ')
        k-=1
    print()
