class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        result = []
        graph = {i: set() for i in range(numCourses)}
        for a, b in prerequisites:
            graph[a].add(b)
        
        path = set()

        def dfs(start):
            if start in path:
                return False
            if start not in graph:
                return True
            path.add(start)
            for neighbor in graph[start]:
                if not dfs(neighbor):
                    return False
            del graph[start]
            path.remove(start)
            result.append(start)
            return True 

        for i in range(numCourses):
            if not dfs(i):
                return []
        
        return result