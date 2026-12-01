class Solution:
    # Below solution has O(n log n) complexity due to the sorting of counts
    # def order_by_value(self, counts: dict):
    #     return {k:v for k, v in sorted(counts.items(), key = lambda item: item[1], reverse = True)}

    # def topKFrequent(self, nums: List[int], k: int) -> List[int]:
    #     counts = {}
    #     for n in nums:
    #         counts[n] = counts.get(n, 0) + 1

    #     # print(counts)
    #     sorted_counts = self.order_by_value(counts)

    #     return list(sorted_counts.keys())[:k]

    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}
        freq = [[] for i in range(0, len(nums) + 1)]
        for n in nums:
            counts[n] = counts.get(n, 0) + 1

        for item, count in counts.items():
            freq[count].append(item)

        result = []
        for items in range(len(freq) - 1, 0, -1):
            for i in freq[items]:
                result.append(i)
                if len(result) == k:
                    return result

        