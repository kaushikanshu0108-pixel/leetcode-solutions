class Solution:
    def diagonalSort(self, mat: list[list[int]]) -> list[list[int]]:
        m = len(mat)
        n = len(mat[0])

        for r in range(m):
            i, j = r, 0
            diagonal = []

            while i < m and j < n:
                diagonal.append(mat[i][j])
                i += 1
                j += 1

            diagonal.sort()

            i, j = r, 0
            for value in diagonal:
                mat[i][j] = value
                i += 1
                j += 1

        for c in range(1, n):
            i, j = 0, c
            diagonal = []

            while i < m and j < n:
                diagonal.append(mat[i][j])
                i += 1
                j += 1

            diagonal.sort()

            i, j = 0, c
            for value in diagonal:
                mat[i][j] = value
                i += 1
                j += 1

        return mat