class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        sumMap = dict()
        for index, value in enumerate(nums):
            diff = target - value
            if diff in sumMap:
                return [sumMap[diff], index]
            sumMap[value] = index
        return []
