class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        row, col = len(grid), len(grid[0])
        count = 0
        def island(x,y):
            if x < 0 or x >= row or y < 0 or y >= col or grid[x][y] != '1':
                return # False
            else:
                grid[x][y] = '0'
                island(x+1, y)
                island(x, y+1)
                island(x-1, y)
                island(x, y-1)
        for i in range(row):
            for j in range(col):
                if grid[i][j] == '1':
                    count += 1
                    island(i,j)
        for i in grid:
            print(*i)
        return count 