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
            
class Node:
    def __init__(self, data=None, next=None):
        self.data = data
        self.next = next

class SinglyLinkedList:
    def __init__(self, data):
        self.head = Node(data)
    
    def insert_at_beginning(self, data):
        temp = Node(data, self.head)
        temp_head = self.head
        temp.next = temp_head
        self.head = temp
    
    def traverse(self):
        temp = self.head
        print("Head: ",temp.data)
        while temp.next != None:
            print(temp.data)
            temp = temp.next

Sll = SinglyLinkedList(10)
Sll.traverse()
print("==")
Sll.insert_at_beginning(5)   
Sll.traverse()         
