class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # Complexity: O(n^2)
        # arr = []
        # for idx, i in enumerate(nums):
        #     result = 1
        #     for idx1, j in enumerate(nums):
        #         if idx != idx1:
        #             result *= j
        #     arr.append(result)

        # return arr

        prefix = [1 for i in range(len(nums))]
        suffix = [1 for i in range(len(nums))]
        p_idx = 1
        s_idx = len(nums) - 2
        while p_idx < len(nums):
            # print(p_idx, '===', prefix[p_idx - 1], '====', nums[p_idx - 1])
            prefix[p_idx] = prefix[p_idx - 1] * nums[p_idx - 1]
            p_idx += 1
        while s_idx >= 0:
            suffix[s_idx] = suffix[s_idx + 1] * nums[s_idx + 1]
            s_idx -= 1
        
        result = []
        for idx in range(len(nums)):
            result.append(prefix[idx] * suffix[idx])
        # print(result)
        return result




