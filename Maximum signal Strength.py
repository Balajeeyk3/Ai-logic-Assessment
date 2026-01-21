n = int(input())
arr=list(map(int,input().split()))
k=int(input())
curr_sum=sum(arr[:k])
max_sum = curr_sum
for i in range(k,n):
    curr_sum=curr_sum-arr[i-k]+arr[i]
    max_sum=max(max_sum,curr_sum)
print(max_sum)
