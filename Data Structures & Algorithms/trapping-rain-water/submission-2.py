class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        if n<=2:
            return 0

        prefix=[0]*n
        pre_max=height[0]
        for i in range(1,n):
            if height[i]>pre_max:
                pre_max=height[i]
            prefix[i]=pre_max
        
        suffix=[0]*n
        suf_max=height[n-1]
        for i in range(n-2,-1,-1):
            if height[i]>suf_max:
                suf_max=height[i]
            suffix[i]=suf_max

        total_water=0
        for i in range(n):
            min_wall=min(prefix[i],suffix[i])
            water=max(min_wall-height[i],0)
            total_water+=water
            

        return total_water
                     
