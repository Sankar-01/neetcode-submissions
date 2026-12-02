class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        arr = sorted(set(nums))

        long = 1
        ln = 1
        for i in range(1,len(arr)):
            if arr[i]-arr[i-1]==1:
                ln+=1
            else:
                long = max(long,ln)
                ln=1
        return max(long,ln)