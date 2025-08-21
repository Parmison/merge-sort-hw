def merge(mylist,low,mid,high):
    c = []
    start1 = low
    start2 = mid+1

    while start1 <= mid and start2 <= high:
        if mylist[start1] > mylist[start2]:
            c.append(mylist[start1])
            start1 +=1
        else:
            c.append(mylist[start2])
            start2 +=1
    while start1 <= mid:
        c.append(mylist[start1])
        start1 +=1
    while start2 <= high:
        c.append(mylist[start2])
        start2 +=1
    k = 0
    for i in range(low,high+1):
        mylist[i] = c[k]
        k +=1
def merge_sort(mylist,low,high):
    if low < high:
        mid = (low + high)// 2
        merge_sort(mylist,low,mid)
        merge_sort(mylist, mid+1,high)
        merge(mylist, low, mid, high)

mylist = [13,12,3,35,19]
n = len(mylist)
merge_sort(mylist,0,n-1)
print(mylist)