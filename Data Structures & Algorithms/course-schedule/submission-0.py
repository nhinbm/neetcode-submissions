class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        indegree = [0] * numCourses
        adj_list = {i: [] for i in range(numCourses)}
        q = deque()
        visited_count = 0

        # Count in-degree
        for prev, cur in prerequisites:
            indegree[cur] += 1
            adj_list[prev].append(cur)
        
        
        # Check indegree = 0
        for idx in range(len(indegree)):
            if indegree[idx] == 0:
                q.append(idx)
        
        # Loop
        while len(q):
            course = q.popleft()
            visited_count += 1

            for nei in adj_list[course]:
                indegree[nei] -= 1

                if indegree[nei] == 0:
                    q.append(nei)
        
        return visited_count == numCourses
            
