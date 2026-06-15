# n=int(input())
# a=list(map(int,input().split()))

# for i in range(len(a)):
        
#     if a[i]==max(a[i:]):
#         print(a[i],end=' ')
        
        
        
n=int(input())
a=list(map(int,input().split()))
for i in range(n):
    for j in range(i+1,n):
        if a[i]<a[j]:
            break
    else:
        print(a[i])
            
        
            
            
    
    