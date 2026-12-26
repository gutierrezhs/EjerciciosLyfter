class Node:
    def __init__(self, value):
        self.value = value
        self.prev = None  # Reference to the previous node
        self.next = None  # Reference to the next node


class Deque:
    def __init__(self):
        self.head = None  # First element (left)
        self.tail = None  # Last element (right)

    def push_left(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node

    def push_right(self, value):
        new_node = Node(value)
        if self.tail is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node

    def pop_left(self):
        if self.head is None:
            return None  # Empty deque

        removed_value = self.head.value
        if self.head == self.tail:
            self.head = None
            self.tail = None
        else:
            self.head = self.head.next
            self.head.prev = None

        return removed_value

    def pop_right(self):
        if self.tail is None:
            return None  # Empty deque

        removed_value = self.tail.value
        if self.head == self.tail:
            self.head = None
            self.tail = None
        else:
            self.tail = self.tail.prev
            self.tail.next = None

        return removed_value

    def print_deque(self):
        current = self.head
        if current is None:
            print("Empty deque")
            return

        output = "None <-> "
        while current is not None:
            output += f"[{current.value}] <-> "
            current = current.next
        output += "None"
        print(output)

dq = Deque()

dq.push_right(10)
dq.push_right(20)
dq.push_right(30)
dq.push_right(40)
dq.push_left(5)
dq.push_left(15)
dq.push_left(25)
dq.print_deque() 

print("Extracted from the left:", dq.pop_left())
print("Extracted from the right:", dq.pop_right())
dq.print_deque()