# ============================================================
# Q40. Detect Loop in Linked List (Floyd's Cycle Detection)
# Input: head=[3,2,0,-4], pos=1  Output: true
# Input: head=[1], pos=-1        Output: false
# ============================================================

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def build_linked_list_with_cycle(values, pos):
    if not values:
        return None
    nodes = [ListNode(v) for v in values]
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]
    if pos != -1:
        nodes[-1].next = nodes[pos]  # Create cycle
    return nodes[0]

def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            return True
    return False

# Tests
test_cases = [
    ([3, 2, 0, -4], 1),   # True
    ([1, 2], 0),           # True
    ([1], -1),             # False
    ([1, 2, 3], -1),       # False
]

for values, pos in test_cases:
    head = build_linked_list_with_cycle(values, pos)
    result = has_cycle(head)
    print(f"Input: head={values}, pos={pos}  =>  Has Cycle: {result}")
