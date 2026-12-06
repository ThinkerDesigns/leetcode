# Final Value of Variable After Performing Operations
class Solution:
    def finalValueAfterOperations(self, operations: list[str]) -> int:
        result = 0
        for x in operations:
            if "-" in x:
                result -= 1
            elif "+" in x:
                result += 1
        return result
