

list  = [1,2,3,4]

head = listnode(0)


_________________________

[1,2,3,4] -> 8080

head ->[0]

_________________________


list1 = [2] -> [4] -> [6]
list2 = [1] -> [3] -> [5] -> [7]

result = [1] -> [2] -> [3] -> [4] -> [5] -> [6] -> [7]

_________________________


list1 = [2] -> [4] -> [6]
list2 = [1] -> [3] -> [5] -> [7]


def mergeList(list1, list2):
    result = listNode(0)     # result -> [0] 8080
    head = result             # head
    while list1 and list2:
        if list1.val <= list2.val:
            head.next = list1
            list1 = list1.next
    return result