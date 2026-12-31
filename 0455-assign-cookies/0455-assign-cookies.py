class Solution(object):
    def findContentChildren(self, g, s):
        """
        :type g: List[int]
        :type s: List[int]
        :rtype: int
        """
        cookiesNums = len(s)
        if cookiesNums == 0:
            return 0
        g.sort()
        s.sort()

        maxNum = 0
        cookieIndice = cookiesNums - 1
        childIndice = len(g) - 1
        while cookieIndice >= 0 and childIndice >= 0:
            if s[cookieIndice] >= g[childIndice]:
                maxNum += 1
                cookieIndice -= 1
                childIndice -= 1
            else:
                childIndice -= 1
        return maxNum  
        