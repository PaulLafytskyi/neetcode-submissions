class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        sortedPairs = []
        for index, value in enumerate(nums):
            sortedPairs.append([value, index])

        sortedPairs.sort()

        left, right = 0, len(nums) - 1

        while left < right:
            cur = sortedPairs[left][0] + sortedPairs[right][0]
            if cur > target:
                right -=1
            elif cur < target:
                left += 1
            else:
                return [ 
                    min(sortedPairs[left][1], sortedPairs[right][1]),
                    max(sortedPairs[left][1], sortedPairs[right][1])
                ]





