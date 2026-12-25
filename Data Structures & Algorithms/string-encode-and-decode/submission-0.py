class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for s in strs:
           encoded += f"{len(s)}#{s}"
        return encoded

    def decode(self, s: str) -> List[str]:
        answer = []
        l = 0
        while l < len(s):
            delim = s.find('#', l)
            length = int(s[l:delim])
            answer.append(s[delim + 1 : delim + 1 + length])
            l = delim + 1 + length
        return answer