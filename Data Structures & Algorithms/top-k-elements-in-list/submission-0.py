class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = defaultdict(int)
        for n in nums:
            d[n] += 1
        
        h = []
        for key, v in d.items():
            heapq.heappush(h, (-v, key))

        outnums = []
        i = 0
        while i < k:
            val, largest = heapq.heappop(h)
            outnums.append(largest)
            i += 1
        return outnums
        
        