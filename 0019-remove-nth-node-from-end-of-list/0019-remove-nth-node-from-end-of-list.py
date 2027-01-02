# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        temp = head
        length = 0

        while temp is not None:
            length +=1
            temp = temp.next

        if length == n:
            temp = head
            head = temp.next
            temp.next = None
            return head

        i = 1
        temp = head
        while i < (length - n):
            i+=1
            temp = temp.next

        temp.next = temp.next.next

        return head

        

        

        