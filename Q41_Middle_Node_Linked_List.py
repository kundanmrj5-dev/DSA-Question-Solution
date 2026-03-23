# ============================================================
# Q41. Find Middle Node of Linked List (Slow/Fast Pointer)
# If two middles exist, return the second one.
# Input: [1,2,3,4,5]    Output: [3,4,5]
# Input: [1,2,3,4,5,6]  Output: [4,5,6]
# ============================================================

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def build_linked_list(values):
    if not values:
        return None
    head = ListNode(values[0])
    curr = head
    for v in values[1:]:
        curr.next = ListNode(v)
        curr = curr.next
    return head

def linked_list_to_array(head):
    result = []
    while head:
        result.append(head.val)
        head = head.next
    return result

def middle_node(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow

# Tests
test_cases = [
    [1, 2, 3, 4, 5],      # Middle: 3
    [1, 2, 3, 4, 5, 6],   # Middle: 4 (second of two middles)
    [1],                   # Middle: 1
    [1, 2],               # Middle: 2
]

for values in test_cases:
    head = build_linked_list(values)
    mid = middle_node(head)
    print(f"Input: {values}  =>  From Middle: {linked_list_to_array(mid)}")
