class Solution:
    def equalPairs(self, grid: list[list[int]]) -> int:
        dictionary = dict()
        total = 0
        n = len(grid)

        for row in grid:
            if str(row) not in dictionary:
                dictionary[str(row)] = 1
            else:
                dictionary[str(row)] += 1

        for j in range(n):
            col = []
            for i in range(n):
                col.append(grid[i][j])
            total += dictionary.get(str(col), 0)

        return total