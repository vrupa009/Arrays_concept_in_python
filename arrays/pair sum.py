n=int(input())
a=list(map(int,input().split()))
k=int(input())
for i in range(n):
    for j in range(i+1,n-1):
        if a[i]+a[j]==k:
            print(a[i],a[j])
