class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool: # [1,2,3,3]
        dic = dict() # 1, 2, 3, 3
        for n in nums: # 1 
            if n in dic:
                return True
            else:
                dic[n] = n

        return False