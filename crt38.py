l=list(map(int,input().split()))
n=int(input())
for i in range(n):
    l.append(l.pop(0))
print(l)
