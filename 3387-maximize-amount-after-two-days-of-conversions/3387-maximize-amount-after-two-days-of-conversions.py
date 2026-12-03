class Solution:
    def maxAmount(self, initialCurrency: str, pairs1: List[List[str]], rates1: List[float], pairs2: List[List[str]], rates2: List[float]) -> float:
        # Day 1 DFS
        result = 1.0
        graph = defaultdict(list)
        for i in range(len(pairs1)):
            a, b = pairs1[i]
            graph[a].append((b, rates1[i]))
            graph[b].append((a, 1 / rates1[i]))

        amounts = defaultdict(float)
        def dfs1(current, amount):
            if not current:
                return # prob wont hit but still nice to have
            amounts[current] = amount
            for neighbor, mul in graph[current]:
                if neighbor in amounts:
                    continue
                dfs1(neighbor, amount * mul)
        dfs1(initialCurrency, 1.0)

        # Day 2 DFS
        graph = defaultdict(list)
        for i in range(len(pairs2)):
            a, b = pairs2[i]
            graph[a].append((b, rates2[i]))
            graph[b].append((a, 1 / rates2[i]))

        path = set() 
        def dfs2(current, amount):
            nonlocal result
            if current == initialCurrency:
                return amount
            path.add(current)
            for neighbor, mul in graph[current]:
                if neighbor in path:
                    continue
                result = max(dfs2(neighbor, amount * mul), result)
            path.remove(current)
            return -1
        
        for key, val in amounts.items():
            dfs2(key, val)

        return result



        