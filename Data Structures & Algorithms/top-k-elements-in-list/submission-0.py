class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        map = {}
        for item in nums:
            if item in map:
                map[item]+=1
            else:
                map[item]=1
        
        return [key for key,val in sorted(map.items(),key=lambda x:x[1],reverse=True)[:k]]