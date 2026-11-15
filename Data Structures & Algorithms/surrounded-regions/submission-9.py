class Solution:
    def solve(self, grid: List[List[str]]) -> None:
        row = len(grid)
        col = len(grid[0])
        def dfs(r,c):
            if r<0 or c<0 or r == row or c == col or grid[r][c] != 'O':
                return 
            grid[r][c] ='#'
            dfs(r-1,c)
            dfs(r+1,c)
            dfs(r,c-1)
            dfs(r,c+1) 
        for r in range(row):
            if grid[r][0] == 'O':
                dfs(r,0)
            if grid[r][col-1] == 'O':
                dfs(r,col-1)
        for c in range(col):
            if grid[0][c] == 'O':
                dfs(0,c)
            if grid[row-1][c] == 'O':
                dfs(row-1,c)
        for i in range(row):
            for  j in range(col):
                if grid[i][j] == 'O':
                    grid[i][j] = 'X'
                elif grid[i][j] == '#':
                    grid[i][j] = 'O'
                
                
