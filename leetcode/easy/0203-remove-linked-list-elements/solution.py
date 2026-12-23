class Solution:
    def removeElements(self, head: ListNode | None, val: int) -> ListNode | None:
        # Sentinel node so removing the head needs no special case
        dummy = ListNode(next=head)
        prev = dummy
        while prev.next:
            if prev.next.val == val:
                prev.next = prev.next.next
            else:
                prev = prev.next
        return dummy.next
