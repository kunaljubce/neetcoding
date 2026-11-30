class Solution:
    def order_by_value(self, counts: dict):
        return {k:v for k, v in sorted(counts.items(), key = lambda item: item[1], reverse = True)}

    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}
        for n in nums:
            counts[n] = counts.get(n, 0) + 1

        # print(counts)
        sorted_counts = self.order_by_value(counts)

        return list(sorted_counts.keys())[:k]
        