class Solution:
    from bisect import bisect_left
    def binary_search(self, num: List[int], target: int) -> bool:
        if not num or not num[0]:
            return False
        
        idx = self.bisect_left(num, target)
        if idx < len(num) and num[idx] == target:
            return True
        else:
            return False

    def minRow(self, matrix: List[List[int]], target: int) -> int:
        min = 0
        j = len(matrix[0]) - 1
        for i in range(len(matrix)):
            if target > matrix[i][j]:
                min = i + 1
            else:
                break
        return min

    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        if target > matrix[len(matrix) - 1][len(matrix[0]) - 1]:
            return False
        
        row = self.minRow(matrix, target)
        return self.binary_search(matrix[row], target)