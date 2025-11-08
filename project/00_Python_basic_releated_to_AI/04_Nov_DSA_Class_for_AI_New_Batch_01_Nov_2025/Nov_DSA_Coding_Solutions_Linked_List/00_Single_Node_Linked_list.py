class Node:
    """Represents a single node in the linked list."""
    def __init__(self, data):
        self.data = data
        self.next = None  # Pointer to the next node (initially None)

class LinkedList:
    """Represents the linked list data structure."""
    def __init__(self):
        self.head = None  # The head points to the first node

    def append(self, data):
        """Adds a new node to the end of the list."""
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next:  # Traverse to the last node
            current = current.next
        current.next = new_node  # Link the last node to the new node

    def prepend(self, data):
        """Adds a new node to the beginning of the list."""
        new_node = Node(data)
        new_node.next = self.head  # The new node points to the current head
        self.head = new_node      # Update the head to be the new node

    def print_list(self):
        """Traverses the list and prints each node's data."""
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None") # Indicates the end of the list

# Example Usage:
if __name__ == "__main__":
    llist = LinkedList()

    # Append elements
    llist.append(10)
    llist.append(20)
    llist.append(30)
    print("List after appending 10, 20, 30:")
    llist.print_list()

    # Prepend an element
    llist.prepend(5)
    print("List after prepending 5:")
    llist.print_list()
    
    # Append another element
    llist.append(40)
    print("List after appending 40:")
    llist.print_list()
