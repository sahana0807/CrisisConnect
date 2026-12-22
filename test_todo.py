import unittest
from todo import TodoList

class TestTodoList(unittest.TestCase):

    def test_add_task(self):
        todo = TodoList()
        todo.add("Buy milk")
        self.assertEqual(todo.tasks, ["Buy milk"])

    def test_edit_task(self):
        todo = TodoList()
        todo.add("Buy milk")
        todo.edit(0, "Buy bread")
        self.assertEqual(todo.tasks, ["Buy bread"])

    def test_delete_task(self):
        todo = TodoList()
        todo.add("Buy milk")
        todo.delete(0)
        self.assertEqual(todo.tasks, [])

if __name__ == "__main__":
    unittest.main()
