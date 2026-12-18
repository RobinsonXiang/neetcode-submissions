class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        numset = set()
        for num in nums:
            length = len(numset)
            numset.add(num)
            if length == len(numset):
                return True

        return False