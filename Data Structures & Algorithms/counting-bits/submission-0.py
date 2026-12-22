class Solution:
    def countEach(self, m:int):
        res=0
        while m:
            res=res+(m%2) #mod 2 tells us if the last digit was zero or 1
            m=m>>1 #right shifts moves the number to next digit. ex : 1011 becomes 101
        return res
    def countBits(self, n: int) -> List[int]:
        res=[0]*(n+1)
        for i in range(n+1):
            res[i]=self.countEach(i)
        return res

        