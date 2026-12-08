class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        results = []
        temp = []
        def dfs(index):
            if index >= len(nums):
                results.append(temp.copy())
                return
            temp.append(nums[index])
            dfs(index+1)
            temp.pop()
            dfs(index+1)
            return
        dfs(0)
        return results