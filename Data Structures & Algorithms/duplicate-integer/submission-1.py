class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        lookupTable = dict()
        
        for n in nums:
            if n in lookupTable:
                return True
            else: lookupTable[n] = 1
        return False