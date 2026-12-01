class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1
        
        while l <= r:
            mid = (l + r) // 2

            if target == nums[mid]:
                return mid

            if nums[mid] > nums[r]:
                if target < nums[l] or target > nums[mid]:
                    l += 1
                else:
                    r -= 1
            else:
                if target > nums[r] or target < nums[mid]:
                    r -= 1
                else:
                    l += 1
        
        return -1
