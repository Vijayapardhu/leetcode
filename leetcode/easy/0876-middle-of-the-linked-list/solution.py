# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        count=0
        temp=head
        while temp!=head:
            temp=temp.next
            count+=1
        half=count//2
        temp=head
        for i in rangee(half):
            temp=temp.next
        return temp
        