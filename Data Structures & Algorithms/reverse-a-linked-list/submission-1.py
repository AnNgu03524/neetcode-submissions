# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        curr = head

        while curr != None:
            temp = curr.next # store the next node
            curr.next = prev # point current to prev
            prev = curr
            curr = temp      # move to the next node
        
        # when exiting the loop, previous is the last node
        return prev

        

