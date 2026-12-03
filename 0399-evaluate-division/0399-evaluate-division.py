class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        parent = {}
        weight = {} # how much to go from root to this value, use to quickly calculate a / b with relative values
        result = []

        def find(a):
            if a not in parent:
                parent[a] = a
                weight[a] = 1.0

            if parent[a] != a:
                original_parent = parent[a]
                parent[a] = find(parent[a])
                weight[a] *= weight[original_parent]

            return parent[a]


        def union(a, b, value):
            parenta = find(a)
            parentb = find(b)

            if parenta == parentb:
                return False
            
            parent[parenta] = parentb
            weight[parenta] = value * weight[b] / weight[a]
            return True 
        
        for i in range(len(values)):
            a, b = equations[i]
            value = values[i]
            union(a, b, value)

        for a, b in queries:
            if a not in parent or b not in parent:
                result.append(-1.0)
            elif find(a) != find(b):
                result.append(-1.0)
            else:
                result.append(weight[a] / weight[b])
        
        return result
