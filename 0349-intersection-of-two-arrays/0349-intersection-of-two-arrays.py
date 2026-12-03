class Solution(object):
    def intersection(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """
        res = []
        for i in set(nums1):
            for j in set(nums2):
                if i == j:
                    res.append(i)

        return res