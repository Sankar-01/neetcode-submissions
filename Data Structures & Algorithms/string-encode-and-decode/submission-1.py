class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_str=[]
        for item in strs:
            encoded_str.append(f"{len(item)}|{item}")
        return "".join(encoded_str)

    def decode(self, s: str) -> List[str]:
        strs = []
        i=0

        while i<len(s):
            j = s.find('|',i)
            num = int(s[i:j])
            strs.append(s[j+1:j+num+1])
            i=j+num+1
        return strs

            
