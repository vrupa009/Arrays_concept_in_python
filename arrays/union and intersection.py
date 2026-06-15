a=list(map(int,input().split()))
b=list(map(int,input().split()))
s1=list(set(a))
s2=list(set(b))
print('union:',*list(set(s1+s2)))

for i in s1:
    if i in s2:
        print('intersection',*i,end=' ')
    
    