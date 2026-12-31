class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        if k == 0 or len(nums) == 0:
            return []

        d = defaultdict(int)
        for n in nums:
            d[n] += 1

        h = []
        for key,v in d.items():
            heapq.heappush(h, (-v, key))

        output = []
        i = 0
        while i < k:
            qty, largest = heapq.heappop(h);
            output.append(largest)
            i += 1
        return output

        
        
        