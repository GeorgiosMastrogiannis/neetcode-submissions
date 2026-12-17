class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        left = 0
        right = len(nums) - 1

        while left <= right:
            if nums[left] == val:
                nums[left], nums[right] = nums[right], nums[left]
                right -= 1
            else:
                left += 1
        
        return left




"""
- Initialize left = 0 and right = len(nums) - 1.
- If nums[left] == val, swap nums[left] with nums[right] and move right one position backward.
- Otherwise, move left one position forward.
- Repeat until the pointers cross.
"""