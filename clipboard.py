class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
    
class linkedlist:
    def __init__(self, capacity=10):
        self.head = None
        self.tail = None
        self.size = 0
        self.capacity = capacity

    def insert_in_head(self, data):
        newnode = Node(data)
        if self.head == None:
            self.head = newnode
            self.tail = newnode
            self.size += 1
        else:
            newnode.next = self.head
            self.head = newnode
            self.size +=1
        if self.size > self.capacity:
            self.remove_tail()

    def remove_tail(self):
        # Special case: only one node
        if self.head == self.tail:
            self.head = None
            self.tail = None
            self.size = 0
            return
        current = self.head
        while current.next != self.tail:
            current = current.next

        # Remove tail
        current.next = None
        self.tail = current
        self.size -= 1
        
    def delete_by_value(self, value):
        if self.head is None:
            print("List is empty!")
            return False
        
        if self.head.data == value:
            self.head = self.head.next
            self.size -= 1
            if self.head is None:  # List became empty
                self.tail = None
            print(f"Deleted {value}")
            return True
        
        current = self.head
        while current.next:
            if current.next.data == value:
                current.next = current.next.next
                self.size -= 1
                # Update tail if we deleted the last node
                if current.next is None:
                    self.tail = current
                print(f"Deleted {value}")
                return True
            current = current.next
    
        print(f"{value} not found in list")
        return False
    
    def view_all(self):
        if self.head is None:
            print("the L.L is empty")
            return
        current = self.head
        elements = []
        while current:
            elements.append(str(current.data))
            current = current.next
        print(" -> ".join(elements) + " -> None")

    def get_node_by_index(self, index):
        current = self.head
        count = 0
        while current:
            if count == index:
                return current.data  # return the node itself
            current = current.next
            count += 1
        return None
        


