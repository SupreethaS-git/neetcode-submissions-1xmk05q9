class Solution:
    def hammingWeight(self, n: int) -> int:
        res=0
        while n:
            res=res+(n%2) #mod 2 tells us if the last digit was zero or 1
            n=n>>1 #right shifts moves the number to next digit. ex : 1011 becomes 101
        return res
