# ============================================================
# Q42. Merge Two Sorted Linked Lists
# Input: list1=[1,2,4], list2=[1,3,4]  Output: [1,1,2,3,4,4]
# Input: list1=[], list2=[]            Output: []
# Input: list1=[], list2=[0]           Output: [0]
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

def merge_two_lists(list1, list2):
    dummy = ListNode(0)
    curr = dummy
    while list1 and list2:
        if list1.val <= list2.val:
            curr.next = list1
            list1 = list1.next
        else:
            curr.next = list2
            list2 = list2.next
        curr = curr.next
    # Attach the remaining nodes
    curr.next = list1 if list1 else list2
    return dummy.next

# Tests
test_cases = [
    ([1, 2, 4], [1, 3, 4]),
    ([], []),
    ([], [0]),
    ([1, 3, 5], [2, 4, 6]),
]

for v1, v2 in test_cases:
    l1 = build_linked_list(v1)
    l2 = build_linked_list(v2)
    merged = merge_two_lists(l1, l2)
    print(f"list1={v1}, list2={v2}")
    print(f"Merged: {linked_list_to_array(merged)}")
