'''
This is for the DSA assignment - 2
'''

# Task - 1

class DynamicArray:
    
    def __init__(self, capacity=5):
        # Assuming that the initial capacity is 5
        self.capacity = capacity
        self.size = 0
        self.array = []
        
    def append(self, x):
        # Case 1: If the array is not full
        if self.size != self.capacity:
            # Appending and updating the x and the size respectively
            self.array.append(x)
            self.size += 1
        else :
            # Making the new array of twice the capacity
            temp = DynamicArray(2*self.capacity)
            
            # Copying the elements from old array to the new one.
            for index in range(self.size):
                temp.array[index] = self.array[index]
            
            # Updating the actual array
            self.array = temp.array
            
            # Appending and updating the x and the size respectively
            self.array.append(x)
            self.size += 1
    
    def print_array(self):
        print(self.array)
            

listArr = DynamicArray()
listArr.append(10)
listArr.append(9)
listArr.append(8)
listArr.append(7)
listArr.append(6)
listArr.append(5)
listArr.append(8)
listArr.print_array()
                
            
