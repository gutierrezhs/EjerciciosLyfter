class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

    def print_node(self, level=0, prefix="Root: "):
        # Print the current node with indentation based on its depth
        print("    " * level + prefix + str(self.value))
        
        # Recursive call for the children, if they exist
        if self.left is not None:
            self.left.print_node(level + 1, "Left ── ")
        if self.right is not None:
            self.right.print_node(level + 1, "Right ── ")


# --- Use of the structure ---
root1 = Node("Managing director")

root1.left = Node("Operations Manager")
root1.right = Node("Finance Manager")

root1.left.left = Node("Logistics Manager")
root1.left.right = Node("Production Manager")

root1.right.right = Node("General Accountant")

# Print the entire structure
root1.print_node()