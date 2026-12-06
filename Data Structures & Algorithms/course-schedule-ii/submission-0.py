class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj = defaultdict(list)

        for a, b in prerequisites:
            adj[a].append(b)
        
        order = []
        
        #unvisited = 0, visiting = 1, visited = 2
        states = [0] * numCourses
        #node is just the key/index of the course in adj
        def dfs(node):
            state = states[node]
            if state == 2:
                return True
            elif state == 1:
                return False
            #we have visited the current node
            states[node] = 1
            
            #now check all of its neighbors
            for n in adj[node]:
                if not dfs(n):
                    return False
            
            #if the neighbor check didnt return false, the node should be good
            states[node] = 2
            order.append(node)
            return True
            

        for i in range(numCourses):
            if not dfs(i):
                return []

        return order