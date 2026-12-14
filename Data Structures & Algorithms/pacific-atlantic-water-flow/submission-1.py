class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        pacific_set = set()
        pacific_queue = deque()
        atlantic_set = set()
        atlantic_queue = deque()
        rows = len(heights)
        cols = len(heights[0])
        directions = [(1, 0), (-1, 0), (0, -1), (0, 1)]

        for i in range(rows):
            pacific_set.add(f"{i},0")
            pacific_queue.append([i, 0])

            atlantic_set.add(f"{i},{cols - 1}")
            atlantic_queue.append([i, cols - 1])
        
        for i in range(cols):
            pacific_set.add(f"0,{i}")
            pacific_queue.append([0, i])

            atlantic_set.add(f"{rows - 1},{i}")
            atlantic_queue.append([rows - 1, i])
        
        def bfs(source_set, source_queue):
            while len(source_queue):
                r, c = source_queue.popleft()
                
                for dr, dc in directions:
                    nr, nc = dr + r, dc + c
                    if (0 <= nr < rows and 
                        0 <= nc < cols and 
                        f"{nr},{nc}" not in source_set and 
                        heights[nr][nc] >= heights[r][c]):
                        source_queue.append([nr, nc])
                        source_set.add(f"{nr},{nc}")

        bfs(pacific_set, pacific_queue)
        bfs(atlantic_set, atlantic_queue)

        res = []
        for r in range(rows):
            for c in range(cols):
                if (f"{r},{c}" in pacific_set and 
                    f"{r},{c}" in atlantic_set):
                    res.append([r, c])
        
        return res
