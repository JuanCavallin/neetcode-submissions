class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        # start with farthest b and traverse backwards
        graph = defaultdict(list)
        for a, b in prerequisites:
            graph[b].append(a)
        
        path = set()
        visited = set()
        result = []

        def dfs(node):
            nonlocal result
            if node in path:
                return False
            if node in visited:
                return True
            path.add(node)
            result.append(node)
            for neighbor in graph[node]:
                if not dfs(neighbor):
                    return False
            path.remove(node)
            visited.add(node)
            return True
        
        for i in range(numCourses):
            if not dfs(i):
                return []
        
        return result
