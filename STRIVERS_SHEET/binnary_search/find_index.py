"""Problem Statement: You are given a sorted array arr of distinct values and a target value x. You need to search for the index of the target value in the array."""
def binnary_search(arr,target):
    l=0
    r=len(arr)-1
    while l<=r:
        mid=(l+r)//2
        if arr[mid]==target:
            return mid
        elif arr[mid]<target:
            l=mid+1
        elif arr[mid]>target:
            r=mid-1
    return -1
if __name__=="__main__":
    arr=list(map(int,input().split(" ")))
    target=int(input("target:"))
    res=binnary_search(arr,target)
    print(res)
