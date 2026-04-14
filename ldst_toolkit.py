import ctypes

# Task 1: Dynamic Array Simulation  
class DynamicArray:
    def __init__(self, capacity=2):
        self.n = 0
        self.capacity = capacity
        self.A = self._make_array(self.capacity)

    def _make_array(self, c):
        return (c * ctypes.py_object)()

    def append(self, x):
        # Resize logic: double capacity if full 
        if self.n == self.capacity:
            print(f"  [Resize Event] Capacity reached {self.capacity}. Doubling...")
            self._resize(2 * self.capacity)
        self.A[self.n] = x
        self.n += 1

    def _resize(self, c):
        B = self._make_array(c)
        for k in range(self.n):
            B[k] = self.A[k]
        self.A = B
        self.capacity = c

    def pop(self):
        if self.n == 0: return None
        element = self.A[self.n-1]
        self.n -= 1
        return element

    def __str__(self):
        return "[" + ", ".join(str(self.A[i]) for i in range(self.n)) + "]"

# Task 2: Linked List Operations 
class SNode:
    def __init__(self, data):
        self.data = data
        self.next = None

class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self, x):
        new_node = SNode(x)
        new_node.next = self.head
        self.head = new_node

    def insert_at_end(self, x):
        new_node = SNode(x)
        if not self.head:
            self.head = new_node
            return
        curr = self.head
        while curr.next: curr = curr.next
        curr.next = new_node

    def delete_by_value(self, x):
        curr = self.head
        prev = None
        while curr:
            if curr.data == x:
                if prev: prev.next = curr.next
                else: self.head = curr.next
                return
            prev = curr
            curr = curr.next

    def traverse(self):
        elems = []
        curr = self.head
        while curr:
            elems.append(str(curr.data))
            curr = curr.next
        print(" -> ".join(elems) if elems else "Empty List")

class DNode:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None

class DoublyLinkedList:
    def __init__(self):
        self.head = None

    def insert_after(self, target, x):
        curr = self.head
        while curr:
            if curr.data == target:
                new_node = DNode(x)
                new_node.next = curr.next
                new_node.prev = curr
                if curr.next: curr.next.prev = new_node
                curr.next = new_node
                return
            curr = curr.next
        # If target not found and list empty, set as head
        if not self.head:
            self.head = DNode(x)

    def delete_at_position(self, pos):
        if not self.head: return
        curr = self.head
        if pos == 0:
            self.head = curr.next
            if self.head: self.head.prev = None
            return
        for _ in range(pos):
            if not curr: return
            curr = curr.next
        if not curr: return
        if curr.next: curr.next.prev = curr.prev
        if curr.prev: curr.prev.next = curr.next

    def traverse(self):
        elems = []
        curr = self.head
        while curr:
            elems.append(str(curr.data))
            curr = curr.next
        print(" <-> ".join(elems) if elems else "Empty List")

# Task 3: Stack & Queue using Singly Linked List  
class Stack:
    def __init__(self):
        self.ll = SinglyLinkedList()

    def push(self, x):
        self.ll.insert_at_beginning(x) # O(1)  

    def pop(self):
        if not self.ll.head: return None
        val = self.ll.head.data
        self.ll.head = self.ll.head.next
        return val

    def peek(self):
        return self.ll.head.data if self.ll.head else None

class Queue:
    def __init__(self):
        self.head = None
        self.tail = None # Maintain tail for O(1) enqueue  

    def enqueue(self, x):
        new_node = SNode(x)
        if not self.tail:
            self.head = self.tail = new_node
            return
        self.tail.next = new_node
        self.tail = new_node

    def dequeue(self):
        if not self.head: return None
        val = self.head.data
        self.head = self.head.next
        if not self.head: self.tail = None
        return val

    def front(self):
        return self.head.data if self.head else None

# Task 4: Balanced Parentheses Application  
def is_balanced(expr):
    s = Stack()
    pairs = {')': '(', '}': '{', ']': '['}
    for char in expr:
        if char in "({[":
            s.push(char)
        elif char in ")}]":
            if s.peek() == pairs[char]:
                s.pop()
            else:
                return False
    return s.peek() is None

# --- REQUIRED TEST CASES RUNNER ---
if __name__ == "__main__":
    print("=== TASK 1: DYNAMIC ARRAY TEST ===")
    da = DynamicArray(2) # Start with small capacity  
    print("Appending 11 items:")
    for i in range(1, 12): da.append(i)
    print(f"Final Array: {da}")
    print("Performing 3 pops:")
    for _ in range(3): da.pop()
    print(f"Updated Array: {da}\n")

    print("=== TASK 2A: SINGLY LINKED LIST TEST ===")
    sll = SinglyLinkedList()
    sll.insert_at_beginning(10); sll.insert_at_beginning(20); sll.insert_at_beginning(30)
    sll.insert_at_end(100); sll.insert_at_end(200); sll.insert_at_end(300)
    print("After insertions:")
    sll.traverse()
    sll.delete_by_value(100)
    print("After deleting 100:")
    sll.traverse()
    print()

    print("=== TASK 2B: DOUBLY LINKED LIST TEST ===")
    dll = DoublyLinkedList()
    dll.insert_after(None, "A")
    dll.insert_after("A", "B")
    dll.insert_after("B", "C")
    print("Initial DLL:")
    dll.traverse()
    dll.insert_after("B", "X")
    print("After inserting 'X' after 'B':")
    dll.traverse()
    dll.delete_at_position(1)
    print("After deleting at position 1:")
    dll.traverse()
    print()

    print("=== TASK 4: PARENTHESES CHECKER TEST ===")
    tests = ["([])", "([)]", "(((", ""] # Required test strings  124, 125, 126, 127]
    for t in tests:
        res = "Balanced" if is_balanced(t) else "Not Balanced"
        print(f"Input: '{t}' -> Result: {res}")