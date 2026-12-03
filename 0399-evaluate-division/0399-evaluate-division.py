class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        result = []
        graph = defaultdict(list)
        for i in range(len(values)):
            a, b = equations[i]
            value = values[i]
            graph[a].append((b, value)) # TODO: maybe have to swap the order
            graph[b].append((a, 1 / value))
            # 6, 2 3
        
        path = set()
        def dfs(start, end, current):
            if start == end:
                return current
            path.add(start)
            for neighbor, val in graph[start]:
                if neighbor in path:
                    continue
                result = dfs(neighbor, end, current * val)
                if result != -1:
                    return result 
            path.remove(start)
            return -1

        for a, b in queries:
            path = set()
            if a not in graph or b not in graph:
                result.append(-1.0)
            else:
                result.append(dfs(a, b, 1))

        return result