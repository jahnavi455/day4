l=list(map(int,input().split()))
p1=int(input())
p2=int(input())
n=l[p1]
for i in range(p1,p2):
    l[i]=l[i+1]
l[p2]=n
print(l)
