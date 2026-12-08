class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        ans = 0
        min_diff = float('inf')
        
        prefix_sum = 0
        suffix_sum = sum(nums)
        
        for i, num in enumerate(nums):
            prefix_sum += num
            suffix_sum -= num
            
            # Average of the first i + 1 elements
            left_avg = prefix_sum // (i + 1)
            
            # Average of the remaining n - i - 1 elements (0 if none remain)
            right_avg = 0 if i == n - 1 else suffix_sum // (n - i - 1)
            
            diff = abs(left_avg - right_avg)
            
            # Strictly less (<) ensures we keep the smallest index on ties
            if diff < min_diff:
                min_diff = diff
                ans = i
                
        return ans