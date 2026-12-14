def top():
    global t
    print(t)
def seek():
    global t
    print(l[t])
def push(x):
    global t
    t+=1
    l.insert(t,x)
def dele():
    global t
    l.pop(0)
    t-=1
def dis():
    global t
    print(l[:t+1])
def rem(y):
    global t
    k=l.index(y)
    l.pop(k)
    t-=1
l=[0]*15
t=-1
n=int(input('Number of Operations:'))
for i in range(n):
    p=input()
    if p[0]=='1':
        a,b=map(int,p.split())
        push(b)
    elif p[0]=='4':
        a,b=map(int,p.split())
        rem(b)
    else:
        if int(p)==2:
            dele()
        elif int(p)==3:
            seek()
        elif int(p)==5:
            top()
        elif int(p)==6:
            dis()
        else:
            print('Invalid Option')
        
