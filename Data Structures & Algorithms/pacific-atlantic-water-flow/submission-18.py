class Solution:
    def pacificAtlantic(self, grid: List[List[int]]) -> List[List[int]]:
        row = len(grid)
        col = len(grid[0])
        aq = deque()
        aseen = set()
        pq = deque()
        pseen = set()
        for i in range(row):
            pq.append((i,0))
            pseen.add((i,0))
        for j in range(col):
            pq.append((0,j))
            pseen.add((0,j))
        for i in range(row):
            aq.append((i,col-1))
            aseen.add((i,col-1))
        for j in range(col):
            aq.append((row-1,j))
            aseen.add((row-1,j))
        dir = [(-1,0),(1,0),(0,-1),(0,1)]
        def bfs(seen,q):
            while q:
                r,c =  q.popleft()
                for dr , dc in dir:
                    nr = dr+r
                    nc = dc+c
                    if nr>=0 and nc>=0 and nr<row and nc<col and grid[nr][nc]>=grid[r][c] and (nr,nc ) not in seen:
                        q.append((nr,nc))
                        seen.add((nr,nc))
        bfs(aseen,aq)
        bfs(pseen,pq)
        #print(pseen,aseen)
        return list(aseen.intersection(pseen))

