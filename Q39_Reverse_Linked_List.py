# ============================================================
# Q39. Reverse a Singly Linked List
# Input: [1,2,3,4,5]  Output: [5,4,3,2,1]
# ============================================================

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def build_linked_list(values):
    if not values:
        return None
    head = ListNode(values[0])
    current = head
    for val in values[1:]:
        current.next = ListNode(val)
        current = current.next
    return head

def linked_list_to_array(head):
    result = []
    while head:
        result.append(head.val)
        head = head.next
    return result

def reverse_linked_list(head):
    prev = None
    curr = head
    while curr:
        next_node = curr.next
        curr.next = prev
        prev = curr
        curr = next_node
    return prev

# Tests
test_cases = [
    [1, 2, 3, 4, 5],
    [1, 2],
    [],
]

for values in test_cases:
    head = build_linked_list(values)
    reversed_head = reverse_linked_list(head)
    print(f"Input:  {values}")
    print(f"Output: {linked_list_to_array(reversed_head)}")
