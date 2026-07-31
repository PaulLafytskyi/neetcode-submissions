class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        lookupTable = dict()
        for ch in s:
            lookupTable[ch] = lookupTable.get(ch, 0) + 1
        
        for ch in t:
            if lookupTable.get(ch, 0) > 0:
                lookupTable[ch] = lookupTable[ch] - 1
            else:
                return False
        for value in lookupTable.values():
            if value != 0:
                return False
        return True