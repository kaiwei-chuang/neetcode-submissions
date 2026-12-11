class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        maxK = max(piles)
        minK = 1

        while minK < maxK:
            print(minK)
            print(maxK)
            k = (maxK + minK) // 2

            hour_count = 0
            for pile in piles:
                hour_count += pile // k
                if pile % k: 
                    hour_count += 1

            if hour_count > h:
                minK = k+1
            else:
                maxK = k

        print(minK)
        print(maxK)

        return maxK
        