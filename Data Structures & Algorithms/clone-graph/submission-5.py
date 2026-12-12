"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        
        hash_map = {}
        queue = deque([node])

        new_node = Node(node.val)
        hash_map[node] = new_node

        while len(queue):
            cur_node = queue.popleft()

            for nei in cur_node.neighbors:
                if nei not in hash_map:
                    queue.append(nei)
                    hash_map[nei] = Node(nei.val)
            
                hash_map[cur_node].neighbors.append(hash_map[nei])
        
        return hash_map[node]