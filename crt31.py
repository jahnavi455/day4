l=list(map(int,input().split()))
n=l[len(l)-1]
for i in range(len(l)-1,0,-1):
    l[i]=l[i-1]
l[0]=n
print(l)
