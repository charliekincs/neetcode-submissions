class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        ROWS, COLS = len(matrix), len(matrix[0])
        self.sum_matrix = [[0] * (COLS + 1) for _ in range(ROWS + 1)]
        for i in range(ROWS):
            col_prefix = 0
            for j in range(COLS):
                col_prefix += matrix[i][j]
                self.sum_matrix[i + 1][j + 1] = col_prefix + self.sum_matrix[i][j + 1]
                
        
    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        row1, row2, col1, col2 = row1 + 1, row2 + 1, col1 + 1, col2 + 1
        bottom_right = self.sum_matrix[row2][col2]
        bottom_left = self.sum_matrix[row2][col1 - 1]
        top_right = self.sum_matrix[row1 - 1][col2]
        top_left = self.sum_matrix[row1 - 1][col1 - 1]
        return bottom_right - top_right - bottom_left + top_left



        


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)