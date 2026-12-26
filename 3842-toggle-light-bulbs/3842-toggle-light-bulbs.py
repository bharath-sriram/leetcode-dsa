class Solution(object):
    def toggleLightBulbs(self, bulbs):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        res = set()

        for i in bulbs:
            if bulbs.count(i) %2 != 0:
                res.add(i)

        return sorted(res)