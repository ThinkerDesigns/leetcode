# Restore Finishing Order
class Solution:
    def recoverOrder(self, order: List[int], friends: List[int]) -> List[int]:
        result = []
        for x in friends:
            for j in range(len(order)):
                if (order[j] in friends) and (order[j] not in result):
                    result.append(order[j])
        return result
