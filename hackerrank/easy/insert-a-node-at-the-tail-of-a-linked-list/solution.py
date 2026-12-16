#
# SinglyLinkedListNode:
#     int data
#     SinglyLinkedListNode next
#
#
def insertNodeAtTail(head, data):
    new_node =  SinglyLinkedListNode(data)
    if head is None:
        return new_node
