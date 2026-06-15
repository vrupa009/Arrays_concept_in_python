n=int(input())
a=list(map(int,input().split()))
n1=int(input())
b=list(map(int,input().split()))
count=0#f=True
for i in b:
    if i in a:
        count=count+1#pass#else#f=False#berak
if count==n1:#if f==True
        print('yes')
else:
        print("not a subset")