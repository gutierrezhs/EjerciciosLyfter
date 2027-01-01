class Node:
    def __init__(self, value):
        self.value = value
        self.next = None  # Point to the node that is below in the stack


class Stack:
    def __init__(self):
        self.top = None  # Point to the item at the top of the stack

    def push(self, value):
        # Add a new node to the top of the stack.
        new_node = Node(value)
        new_node.next = self.top
        self.top = new_node

    def pop(self):
        # Removes and returns the value of the node at the top.
        if self.top is None:
            raise IndexError("The stack is empty; you cannot perform a pop operation.")
        
        popped_value = self.top.value
        self.top = self.top.next
        return popped_value

    def print_stack(self):
        # Print all the elements from the top to the bottom.
        current = self.top
        if current is None:
            print("Stack empty")
            return

        print("Top -> ", end="")
        while current is not None:
            print(f"[{current.value}]", end=" -> ")
            current = current.next
        print("None")


stack = Stack()

# Add elements (push)
stack.push(10)
stack.push(20)
stack.push(30)
stack.push(40)

# Print the complete structure
stack.print_stack() 

# Remove the last element that was added (LIFO)
item_deleted = stack.pop()
print(f"Item Deleted: {item_deleted}") 

# Print to verify
stack.print_stack() 