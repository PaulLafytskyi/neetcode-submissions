class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        answer = defaultdict(list)
        for string in strs:
            keyMap = [0] * 26
            for character in string:
                keyMap[ord(character) - ord('a')] += 1
            answer[tuple(keyMap)].append(string)
        
        return list(answer.values())
