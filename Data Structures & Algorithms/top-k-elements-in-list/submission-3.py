class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = Counter(nums)
        maxHeap = list()
        for key in counter:
            heapq.heappush_max(maxHeap,(counter[key], key))
        # print(maxHeap)
        answer = []
        for i in range(k):
            answer.append(heapq.heappop_max(maxHeap)[1])
        return answer


