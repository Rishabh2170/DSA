# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        pA = headA
        pB = headB

        dicA = {}

        while pA is not None:
            dicA[pA] = pA.val

            pA = pA.next

        while pB is not None:
            if pB in dicA:
                return pB
            pB = pB.next

        return None
                    
