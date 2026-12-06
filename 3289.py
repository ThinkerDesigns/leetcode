# The Two Sneaky Numbers of Digitville
class Solution:
    def getSneakyNumbers(self, nums: List[int]) -> List[int]:
        freq = {}
        result = []
        for x in nums:
            freq[x] = freq.get(x,0) + 1
        for x in freq:
            if freq[x] > 1:
                result.append(x)
        return result
