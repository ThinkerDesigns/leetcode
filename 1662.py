# Check If Two String Arrays are Equivalent
class Solution:
    def arrayStringsAreEqual(self, word1: list[str], word2: list[str]) -> bool:
        str1 = ""
        str2 = ""
        for x in word1:
            str1 += x
        for x in word2:
            str2 += x
        if str1 == str2:
            return True
        return False
