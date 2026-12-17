class Solution(object):
    def reverse(self, x):
        """
        :type x: int
        :rtype: int
        """
        sign = -1 if x < 0 else 1
        x = abs(x)
        
        max_pos = 2**31 - 1
        max_neg_mag = 2**31
        limit = max_pos // 10
        
        rev = 0
        while x != 0:
            digit = x % 10
            x //= 10
            
            if sign == 1:
                if rev > limit or (rev == limit and digit > 7):
                    return 0
            else:
                if rev > limit or (rev == limit and digit > 8):
                    return 0
                    
            rev = rev * 10 + digit
            
        return rev * sign