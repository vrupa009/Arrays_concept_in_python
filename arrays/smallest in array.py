import array as b
a=list(map(int,input().split()))
n=int(input())
s=a[0]
for i in a:
    if i<s:
        s=i
print(s)