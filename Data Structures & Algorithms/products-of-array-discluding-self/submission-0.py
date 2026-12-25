class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        productOfAll = 1
        numberOfZero = 0
        for n in nums:
            if n != 0:
                productOfAll *= n
            else:
                numberOfZero += 1
        
        answer = []
        for n in nums:
            if numberOfZero > 1:
                answer.append(0)
            elif numberOfZero == 0:
                answer.append(productOfAll // n)
            else:
                if n == 0:
                    answer.append(productOfAll)
                else:
                    answer.append(0)
        
        return answer
            
#  [-1,0,1,2,3]



        