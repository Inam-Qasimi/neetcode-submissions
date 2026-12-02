class Solution:
    from bisect import bisect_left
    def binary_search(self, num: List[int], target: int) -> bool:
        if not num:
            return False
        
        idx = self.bisect_left(num, target)
        if idx < len(num) and num[idx] == target:
            return True
        else:
            return False

    def minRow(self, matrix: List[List[int]], target: int) -> int:
        lo, hi = 0, len(matrix) - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if matrix[mid][-1] >= target:
                hi = mid
            else:
                lo = mid + 1
        return lo

    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        if target > matrix[len(matrix) - 1][len(matrix[0]) - 1]:
            return False
        
        row = self.minRow(matrix, target)
        return self.binary_search(matrix[row], target)