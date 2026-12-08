class Solution:
    def subsets(self, num: list[int]) -> list[list[int]]:
        re=[]
        def gen(curr,i):
            if i==len(num):
                re.append(curr.copy())
                return 
            curr.append(num[i])
            gen(curr,i+1)
            curr.pop()
            gen(curr,i+1)
        gen([],0)
        return re