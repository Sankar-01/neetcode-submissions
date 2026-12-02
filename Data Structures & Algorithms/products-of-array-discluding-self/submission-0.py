class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        result = []
        n = len(nums)
        
        premult = 1
        for i in range(n):
            result.append(premult)
            premult*=nums[i]
        
        sufmult=1
        for i in range(n-1,-1,-1):
            result[i]*=sufmult
            sufmult*=nums[i]
        
        return result