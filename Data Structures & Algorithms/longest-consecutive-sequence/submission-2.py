class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0

        nums_set = set(nums)

        longest = 1
        for n in nums_set:
            if n - 1 in nums_set:
                continue
            else:
                curr_count = 1
                while n + 1 in nums_set:
                    curr_count += 1
                    n += 1
                if curr_count > longest:
                    longest = curr_count

        return longest
        