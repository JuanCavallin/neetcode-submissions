class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        
        def canEat(k):
            days = 0
            for pile in piles:
                days += pile // k
                if pile % k > 0:
                    days += 1 
                # 5 , 4, ,3 ,6 ,8 ,9
                # k = 4
                # 
                if days > h:
                    return False
            return True

        l, r = 1, max(piles)

        while l < r:
            mid = (l + r) // 2
            if canEat(mid):
                print("Can eat", mid)
                r = mid 
            else:
                l = mid + 1

        return l 
