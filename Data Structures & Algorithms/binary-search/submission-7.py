class Solution:
    def midpoint(self, left: int, right: int) -> int:
        return (right + left) // 2
        

    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums) - 1
        mid = self.midpoint(l, r)
        while (l <= r):
            if (nums[mid] == target):
                return mid
            elif (nums[mid] >= target):
                r = mid - 1
                mid = self.midpoint(l, r)
            else:
                l = mid + 1
                mid = self.midpoint(l, r)

        if (nums[mid] == target):
            return mid
        else:
            return -1