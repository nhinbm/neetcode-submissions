# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# Question section:
# Q1: Could the length of the list be zero? -> Yes
# Q2: Do we need to reuse the list?

# Input: 
# [0, 1, 2, 3] -> [3, 2, 1, 0]
# [] -> []

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        current = head
        previous = None

        while current != None:
            next_node = current.next
            current.next = previous
            previous = current
            current = next_node
        
        return previous