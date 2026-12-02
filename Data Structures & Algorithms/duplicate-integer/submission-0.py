class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        map = {}

        for item in nums:
            if item in map:
                return True
            map[item]=1
        return False

