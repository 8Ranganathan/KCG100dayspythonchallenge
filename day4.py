
class Solution(object):
    def smallestEvenMultiple(self, n):
        if n % 2 == 0:
            answer = n
        else:
            answer = n * 2

        return answer
