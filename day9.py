
class Solution(object):
    def isPalindrome(self, x):
        if x < 0:
            return False

        num = str(x)
        reverse_num = num[::-1]

        if num == reverse_num:
            return True
        else:
            return False
