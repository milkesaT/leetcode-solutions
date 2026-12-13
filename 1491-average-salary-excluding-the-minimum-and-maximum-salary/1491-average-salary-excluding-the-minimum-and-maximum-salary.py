class Solution:
    def average(self, salary: list[int]) -> float:
        salary.sort()
        #n=float((salary[1]+salary[-2])/2)
        new=salary[1:-1]
        n=sum(new)/len(new)
        return n