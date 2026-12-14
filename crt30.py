l=list(map(int,input().split()))
n=l[0]
for i in range(len(l)-1):
    l[i]=l[i+1]
l[len(l)-1]=n
print(l)
