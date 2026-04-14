'''
This is for the DSA assignment - 2
'''

# Task - 1

class DynamicArray:
    
    def __init__(self, capacity=5):
        # Assuming that the initial capacity is 5
        self.capacity = capacity
        self.size = 0
        self.array = [None] * self.capacity
        
        
    def append(self, x):
        # Case 1: If the array is not full
        if self.size != self.capacity:
            # Appending and updating the x and the size respectively
            self.array[self.size] = x
            self.size += 1
        else :
            # Making the new array of twice the capacity
            temp = [None] * (2 * self.capacity)
            
            # Copying the elements from old array to the new one.
            for index in range(self.size):
                temp[index] = self.array[index]
            
            # Updating the actual array
            self.array = temp
            
            # Appending and updating the x and the size respectively
            self.array[self.size] = x
            self.size += 1
    
    def pop(self):
        removed = self.array[self.size - 1]
        self.array[self.size - 1] = None
        print(removed)
    
    def print_array(self):
        print(self.array)
            

# listArr = DynamicArray()
# listArr.append(10)
# listArr.append(9)
# listArr.append(8)
# listArr.append(7)
# listArr.append(6)
# listArr.append(5)
# listArr.append(8)
# listArr.print_array()
# listArr.pop()
# listArr.print_array()
                
            
# Task - 2

# (A)
            
class Node:
    def __init__(self, data=None, next=None):
        self.data = data
        self.next = next

class SinglyLinkedList:
    def __init__(self):
        self.head = None
        
        
    def insert_at_beginning(self, data):
        if self.head == None:
            self.head = Node(data)
        else:
            temp = Node(data, self.head)
            self.head = temp
    
    def insert_at_end(self, data):
        
        if self.head == None:
            self.head = Node(data)
            
        else:
            temp = self.head
            
            while temp.next is not None:
                temp = temp.next
            temp.next = Node(data)
                
    
    def traverse(self):
        if self.head == None:
            print("List is Empty")
        else:
            temp = self.head
            print(temp.data)
            while temp.next is not None:
                temp = temp.next
                print(temp.data)

Sll = SinglyLinkedList() 
Sll.insert_at_end(10)
Sll.insert_at_end(20)
Sll.insert_at_end(30)
print("before adding")
Sll.traverse()
Sll.insert_at_beginning(44)
print("after adding")
Sll.traverse()
Sll.insert_at_end(40)
Sll.insert_at_end(50)
Sll.insert_at_end(60)
Sll.insert_at_end(70)
print("final -->")
Sll.traverse()