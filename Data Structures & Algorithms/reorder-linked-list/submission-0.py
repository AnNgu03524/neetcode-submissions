# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # edge case: one or no elements
        if not head or not head.next:
            return

        # find middle of list using fast and slow ptrs
        slow = head
        fast = head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        mid = slow # middle
        
        # reverse links from middle to end
        prev = None
        curr = mid.next # point to the second half of the list
        mid.next = None # split off the first half of hte list
        
        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp 

        # traverse the list and reverse it
        start = head
        end = prev

        while end: # len(second half) <= len(first half)
            temp = start.next
            start.next = end
            start = temp

            temp = end.next
            end.next = start
            end = temp




        