t=[]
l=-1
s=input()
r=''
d={'-':1,'+':1,'*':2,'/':2,'^':3}
for i in s:
    if i.isalnum():
        r+=i
    elif i==')':
        while t[l]!='(':
            r+=t.pop(-1)
            l-=1
        t.pop(-1)
        l-=1
    elif i=='(':
        l+=1
        t.insert(l,i)
    elif i in '+-*/^':
        while l>=0 and t[l]!='(' and d[t[l]]>=d[i]:
            r+=t.pop(-1)
            l-=1
        l+=1
        t.insert(l,i)
while l>=0:
    r+=t.pop(-1)
    l-=1
print(r)
