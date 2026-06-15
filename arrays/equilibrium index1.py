n=int(input())
b=list(map(int,input().split()))
for i in b:
    left=sum(b[i:])
    right=sum(b[:i+1])
    if left==right:
        print(i)
        break
    
