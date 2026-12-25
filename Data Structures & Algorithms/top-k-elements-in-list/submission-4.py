class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        groupedNums = defaultdict(int)
        heap = []
        for n in nums:
            groupedNums[n] += 1
        
        for key in groupedNums.keys():
            heapq.heappush(heap, (groupedNums[key], key))
            if len(heap) > k:
                heapq.heappop(heap)

        res = []
        for i in range(k):
            res.append(heapq.heappop(heap)[1])
        return res



        


