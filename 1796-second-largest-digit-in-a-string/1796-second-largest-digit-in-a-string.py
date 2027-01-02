class Solution(object):
    def secondHighest(self, s):
        """
        :type s: str
        :rtype: int
        """
        nums = []
        for i in s:
            if i.isdigit():
                nums.append(int(i))
        
        nums = sorted(list(set(nums)))
        
        if len(nums) < 2:
            return -1
        else:
            return nums[-2]