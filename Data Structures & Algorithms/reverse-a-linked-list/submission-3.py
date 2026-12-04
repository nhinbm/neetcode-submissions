# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# Constraint:
# the length of the list could be 0 or not?
# do we have negative value in the list?
# could we create a new list node or we should reuse the head?

# Input: [0, 1, 2, 3]
# Expected: [3, 2, 1, 0]
# Explain:
# prev = None 
# (1) 0 -> 1 -> 2 -> 3
#    cur  next
# (2) 0    1 -> 2 -> 3
#   prev  cur  next        
# (3) 0 <- 1    2 -> 3
#         cur  next
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        cur = head

        while cur:
            next_node = cur.next # 1. Store the next node
            cur.next = prev
            prev = cur
            cur = next_node
        
        return prev

        
        