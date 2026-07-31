class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        lookupTable = dict()
        for string in strs:
            key = ''.join(sorted(string))
            if key in lookupTable:
                lookupTable[key] = lookupTable[key] + [string]
            else:
                lookupTable[key] = [string]
        
        return list(lookupTable.values())