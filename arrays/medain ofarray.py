n=int(input())
a=list(map(int,input().split()))
a.sort()
if len(a)%2==0:
    c=(len(a)//2)-1
    median=a[c]
else:
    d=(len(a)//2)
    median=a[d]
print(median)
        
