import heapq

class Solution:
    def minTimeToReach(self, moveTime: List[List[int]]) -> int:
        cost = [1, 2] # alternates
        result = float('inf') # later block paths that are longer than dis
        direction = [
            [1, 0],
            [0, 1],
            [-1, 0],
            [0, -1]
        ]
        queue = [(0, 0, 0, 0)] # x, y, current_cost, idx for how much cost to add 
        dist = {}
        n = len(moveTime) - 1
        m = len(moveTime[0]) - 1
        while queue:
            current_cost, y, x, idx = heapq.heappop(queue)

            if x == m and y == n:
                return current_cost

            for r, c in direction:
                r += y
                c += x

                if r < 0 or c < 0 or r >= len(moveTime) or c >= len(moveTime[0]):
                    continue

                new_cost = max(current_cost, moveTime[r][c]) + cost[idx]

                if (r, c) not in dist or dist[(r, c)] > new_cost:
                    heapq.heappush(queue,(max(current_cost, moveTime[r][c]) + cost[idx], r, c, abs(idx - 1)))
                    dist[(r, c)] = new_cost
        
        return result

        