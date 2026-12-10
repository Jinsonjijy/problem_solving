"""
Given a sorted array of unique positive integers arr, your task is to return the kᵗʰ missing positive number that is not present in arr.

The array is guaranteed to be strictly increasing, and the missing numbers are those positive integers that do not appear in arr but would appear in a full sequence starting from 1.

Example 1:
Input: arr = [3, 5, 7, 10], k = 6

Output: 9

Explanation:

The missing numbers are [1, 2, 4, 6, 8, 9, 11, ...]. The 6ᵗʰ missing number is 9.

Example 2:
Input: arr = [1, 4, 6, 8, 9], k = 3

Output: 5

Explanation:

The missing numbers are [2, 3, 5, 7, 10, ...]. The 3ʳᵈ missing number is 5.

Now Your Turn!
Pick the correct output for the given input
Input: arr = [2, 3, 7, 11, 15], k = 5


9

10

5

8
Still unsure what the problem is asking ?

Let’s go through a few more examples, step by step, to make it clearer.

Constraints:
1 <= arr.length <= 1000

1 <= arr[i] <= 2000

1 <= k <= 1000

arr[i] < arr[j] for all 1 <= i < j <= arr.length

Advertisements


Fun Facts
Fun Fact 1
Fun Fact 2
28

123
"""
def finding_missing_positive_number(arr,k):
    l=0
    r=len(arr)
    ans=-1
    while l<=r:
        mid=(l+r)//2
        missing_ind=arr[mid]-(mid+1)
        if missing_ind>=k:
            ans=mid+k
            r=mid-1
        else:
            l=mid+1
    return ans
arr=list(map(int,input().split(" ")))
k=int(input("enter the position"))
print(finding_missing_positive_number(arr,k))