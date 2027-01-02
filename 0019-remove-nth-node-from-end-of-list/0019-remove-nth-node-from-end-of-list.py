# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        sp = head
        fp = head 

        for _ in range(n):
            fp = fp.next

        if fp == None:
            return head.next

        while fp.next is not None:
            sp = sp.next
            fp = fp.next

        
        sp.next = sp.next.next

        return head
        

        

        