# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        prev = None
        temp = head  
        while temp is not None:  
            next_node = temp.next  
            temp.next = prev  
            prev = temp
            temp = next_node
        return prev  
            