class Solution(object):
    def reverse(self, x):
        rev = 0
        sign = -1 if x < 0 else 1
        x = abs(x)
        while x != 0:
            pop = x % 10
            x //= 10
            if rev > (2**31 - 1) // 10 or (rev == (2**31 - 1) // 10 and pop > 7):
                return 0
            rev = rev * 10 + pop
        return sign * rev

                
            

        """
        :type x: int
        :rtype: int
        """
        