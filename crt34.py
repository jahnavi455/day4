def top():
    global t1,t2
    print(t1)
def seek():
    global t1,t2
    print(s1[t1])
def push(x):
    global t1,t2
    if t1==-1:
        t1+=1
        s1.insert(t1,x)
    else:
        while t1>=0:
            t2+=1
            s2.insert(t2,s1.pop(t1))
            t1-=1
        t1+=1
        s1.insert(t1,x)
        while t2>=0:
            t1+=1
            s1.insert(t1,s2.pop(t2))
            t2-=1
def dele():
    global t1,t2
    s1.pop(t1)
    t1-=1
def display():
    global t1,t2
    while t1>=0:
        t2+=1
        s2.insert(t2,s1.pop(t1))
        t1-=1
    print(s2[:t2+1])
    while t2>=0:
        t1+=1
        s1.insert(t1,s2.pop(t2))
        t2-=1
def remove(y):
    global t1
    k=s1.index(y)
    s1.pop(k)
    t1-=1
s1=[0]*15
s2=[0]*15
t1=-1
t2=-1
n=int(input('Number of Operations:'))
for i in range(n):
    p=input()
    if p[0]=='1':
        a,b=map(int,p.split())
        push(b)
    elif p[0]=='4':
        a,b=map(int,p.split())
        remove(b)
    else:
        if int(p)==2:
            dele()
        elif int(p)==3:
            seek()
        elif int(p)==5:
            top()
        elif int(p)==6:
            display()
        else:
            print('Invalid Option')


        

        
