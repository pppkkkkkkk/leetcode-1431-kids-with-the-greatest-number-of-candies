class Solution:
    def kidsWithCandies(self, candies: List[int], extraCandies: int) -> List[bool]:
        result, curMax = [], max(candies)
        for i in range(len(candies)):
            tmp = False
            if candies[i]+extraCandies>=curMax:
                tmp = True
            result.append(tmp)
    
        return result
