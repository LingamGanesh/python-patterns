m = int(input())
n = int(input())
for i in range(1,m+1):
    k =m+n
    for j in range(1,n+1):
        if(i==1 or i==m or j == 1 or  j == n):
            print(str(k),end=' ')
        else:
            print(' ',end=' ')
        k+=1
    print()