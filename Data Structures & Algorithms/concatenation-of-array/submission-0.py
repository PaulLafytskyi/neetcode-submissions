class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        n = len(nums)
        ans = [-9] * (n * 2)
        for index, value in enumerate(nums):
            ans[index] = value
            nextIndex = index * 2
            nextIndex = index + n
            ans[nextIndex] = value
        return ans