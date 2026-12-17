"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        newNodes = {}
        head=Node()
        def dfs(node,head):
            if node is None:
                return None
            if node.val in newNodes:
                return newNodes[node.val]
            
            head=Node(node.val,[])
            newNodes[node.val]=head

            for nei in node.neighbors:
                n=dfs(nei,None)
                head.neighbors.append(n)

            return head
        
        return dfs(node,head)
        