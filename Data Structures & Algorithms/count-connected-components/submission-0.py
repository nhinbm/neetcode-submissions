class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        visited = set()
        q = deque()
        adj_list = {i: [] for i in range(n)}
        count = 0

        # Adj list
        for n1, n2 in edges:
            adj_list[n1].append(n2)
            adj_list[n2].append(n1)
        
        # Loop
        for i in range(n):
            if i in visited:
                continue
                    
            q.append(i)
            
            while q:
                node = q.popleft()

                for nei in adj_list[node]:
                    if nei not in visited:
                        q.append(nei)
                        visited.add(nei)
            
            count += 1
        
        return count
                