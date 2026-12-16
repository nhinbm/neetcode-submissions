class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n - 1:
            return False
        
        adj_list = {i: [] for i in range(n)}
        visited = set()

        # Update adj_list
        for n1, n2 in edges:
            adj_list[n1].append(n2)
            adj_list[n2].append(n1)
        
        # Loop
        q = deque([0])
        visited.add(0)

        while len(q):
            node = q.popleft()

            for nei in adj_list[node]:
                if nei not in visited:
                    visited.add(nei)
                    q.append(nei)
        
        return len(visited) == n


        