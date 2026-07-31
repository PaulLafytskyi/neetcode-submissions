class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        lookupTable = defaultdict(list)
        for string in strs:
            counter = [0] * 26
            for ch in string:
                counter[ord(ch) - ord('a')] += 1

            lookupTable[tuple(counter)].append(string)
        return list(lookupTable.values())