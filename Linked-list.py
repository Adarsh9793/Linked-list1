'''class node:
    def _init_(self , value):
        self.val = value
        self.next = None

class LinkedList:
    head = None

    def printLinkedList(self):
        temp = self.head
        while temp != None:
            print(temp.val , end = " ")
            temp = temp.next

    def insertionAtTail(self , value):
        if self.head == None:
            self.head = node(value)
            return
        temp = self.head
        while temp.next != None:
            temp = temp.next
        
        temp.next = node(value)


linkedList = LinkedList()
linkedList.insertionAtTail(1)
linkedList.insertionAtTail(2)
linkedList.insertionAtTail(3)
linkedList.printLinkedList()  # Output: 1 2 3'''

class Node:
    def __init__(self, value):
        self.val = value
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def printLinkedList(self):
        temp = self.head
        while temp is not None:
            print(temp.val, end=" ")
            temp = temp.next
        print()  # for newline

    def insertionAtTail(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            return
        temp = self.head
        while temp.next is not None:
            temp = temp.next
        temp.next = new_node


# Test
linkedList = LinkedList()
linkedList.insertionAtTail(1)
linkedList.insertionAtTail(2)
linkedList.insertionAtTail(3)

linkedList.printLinkedList()
