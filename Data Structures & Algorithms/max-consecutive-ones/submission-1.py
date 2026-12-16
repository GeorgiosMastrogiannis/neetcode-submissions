class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        max_cons_ones = 0
        temp_max_cons_ones = 0

        for num in nums:
            if num == 1:
                temp_max_cons_ones += 1
            else:
                max_cons_ones = max(max_cons_ones, temp_max_cons_ones)
                temp_max_cons_ones = 0
                
        return max(max_cons_ones, temp_max_cons_ones)