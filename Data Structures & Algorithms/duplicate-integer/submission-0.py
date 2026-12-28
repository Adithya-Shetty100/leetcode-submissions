class Solution:
    a = dict()
    def hasDuplicate(self, nums: List[int]) -> bool:
        a = dict()
        for x in nums:
            if x in a:
                return True
            a[x] = 1
        return False