class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        map = defaultdict(list)
        for word in strs:
            key_word = "".join(sorted(word))
            map[key_word].append(word)
        return list(map.values())
