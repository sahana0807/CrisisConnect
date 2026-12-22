class TodoList:
    def __init__(self):
        self.tasks = []

    def add(self, title):
        self.tasks.append(title)

    def edit(self, index, new_title):
        if 0 <= index < len(self.tasks):
            self.tasks[index] = new_title

    def delete(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks.pop(index)
