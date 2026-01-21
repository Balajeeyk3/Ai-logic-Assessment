def merge_time_slots(intervals):
    if not intervals:
        return[]
        
    intervals.sort(key=lambda x:x[0])
    
    merged = [intervals[0]]
    for start, end in intervals[1:]:
        l_start, l_end= merged[-1]
        if start<=l_end:
            merged[-1][1]=max(l_end,end)
        else:
            merged.append([start,end])
    return merged
n = int(input())
numbers=[]
while len(numbers)<n*2:
    parts=list(map(int,input().split()))
    numbers.extend(parts)
     
intervals=[[numbers[i],numbers[i+1]] for i in range(0, len(numbers),2)]
for start, end in merge_time_slots(intervals):
    print(start,end)
 