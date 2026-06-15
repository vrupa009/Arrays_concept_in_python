import array as b
a=b.array('i',list(map(input().split())))
n=int(input())
s=a[0]
for i in a:
    if i>s:
        s=i
print(s)