l=list(map(int,input().split()))
p=int(input())
n=l[p]
for i in range(p,len(l)-1):
    l[i]=l[i+1]
l[len(l)-1]=n
print(l)
