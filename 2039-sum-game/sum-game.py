class Solution:
    def sumGame(self, num: str) -> bool:
        n=len(num)
        mid=n//2
        sum1=sum(int(i)for i in num[:mid] if i !='?' )
        sum2=sum(int(i)for i in num[mid:] if i!='?')
        qu1=num[:mid].count("?")
        qu2=num[mid:].count("?")
        if (qu1+qu2)%2!=0:
            return True
        return 2*(sum1-sum2)!=9*(qu2-qu1)