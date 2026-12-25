class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        groupedNums = defaultdict(int)
        for n in nums:
            groupedNums[n] += 1

        freqArray = [[] for i in range(len(nums) + 1)]


        for key in groupedNums.keys():
            occurance = groupedNums[key]
            freqArray[occurance].append(key)
        
        answer = []
        for i in range(len(freqArray) - 1, 0, -1):
            for num in freqArray[i]:
                answer.append(num)
                if len(answer) == k:
                    return answer