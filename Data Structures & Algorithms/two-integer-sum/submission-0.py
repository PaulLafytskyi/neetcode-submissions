class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        lookupTable = dict()
        for i, v in enumerate(nums):
            if v in lookupTable:
                return [lookupTable[v], i]
            lookupTable[target - v] = i
        return [-1, -1]
    





