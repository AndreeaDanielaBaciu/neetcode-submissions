class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = Counter(nums)
        top_k = heapq.nlargest(k, count.items(), key=lambda x: x[1])
        result = [item for item, freq in top_k]
        return result

        