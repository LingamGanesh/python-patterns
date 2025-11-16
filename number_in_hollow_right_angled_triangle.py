n = int(input())
for i in range(1,n+1):
    for j in range(1,i+1):
        if( i ==n or j ==i or j ==1):
            print(str(j),end=' ')
        else:
            print(' ',end=' ')
    print()
