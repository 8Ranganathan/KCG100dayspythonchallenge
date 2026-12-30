
class Solution(object):
    def subtractProductAndSum(self, n):
        product = 1
        sum_1 = 0

        while n > 0:
            digit = n % 10
            product = product * digit
            sum_1 = sum_1 + digit
            n = n // 10

        answer = product - sum_1
        return answer
