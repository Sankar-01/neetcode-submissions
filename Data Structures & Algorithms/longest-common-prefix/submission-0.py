class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        n = len(strs)

        s1 = min(strs)
        s2 = max(strs)
        prefix = ""

        for i in range(len(s1)):
            if s1[i]!=s2[i]:
                break
            prefix += s1[i]
        return prefix
