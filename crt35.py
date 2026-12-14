def rear():
    global r,f
    print(r)
def front():
    global r,f
    print(f)
def enqueue(p):
    global r,f
    r+=1
    l.insert(r,p)
def dequeue():
    global r,f
    f+=1
def display():
    global r,f
    print(l[f:r+1])
def rem(y):
    global r,f
    k=l.index(y)
    for i in range(k):
        l[i]=l[i+1]
    f+=1
    
l=[0]*15
f=0
r=-1
n=int(input())
for i in range(n):
    a=input()
    if a[0]=='1':
        x,y=map(int,a.split())
        enqueue(y)
    elif a[0]=='4':
        x,y=map(int,a.split())
        rem(y)
    else:
        if int(a)==2:
            dequeue()
        elif int(a)==3:
            display()
        elif int(a)==5:
            rear()
        elif int(a)==6:
            front()
        else:
            print('Invalid Option')
