class Task:
    def __init__(self, description):
        self.description = description
        self.next = None

class TaskList:
    def __init__(self):
        self.head = None
        self.tail = None

    def add_task(self, description):
        new_node = Task(description)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            temp_node = self.head
            while temp_node.next is not None:
                temp_node = temp_node.next
            
            temp_node.next = new_node
            self.tail = new_node

    def get_head(self):
        return self.head