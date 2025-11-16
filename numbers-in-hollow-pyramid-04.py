n = int(input())
k = n
for i in range(1,n+1):
    if(i == 1):
        print((n-i)*' ' + str(n))
    elif(i ==n):
        for j in range(1,i+1):
            print(str(k),end=' ')
            k+=1
        print()
    else:
        left_spaces = (n-i) *' '
        hollow_spaces=" "*(2*i-4)
        print(left_spaces+str(n)+' '+hollow_spaces+str(i+4))
