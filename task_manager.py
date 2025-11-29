#db code
import sqlite3
conn = sqlite3.connect("task_manager.db")
c = conn.cursor()

c.execute("""
CREATE TABLE IF NOT EXISTS tasks(
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          task_name TEXT NOT NULL,
          task_done BOOLEAN 
)
""")
conn.commit()
 
#python code for task_manager
class Task:
    def __init__(self, description):
        self.description = description
        self.completed = False

    def mark_complete(self):
        self.completed = True
  
class TaskManager:
    def __init__(self):
        self.tasks = []
        
        self.conn = sqlite3.connect("task_manager.db")
        self.c = self.conn.cursor()


    def add_task(self, description):
        new_task = Task(description)
        self.tasks.append(new_task)
        self.c.execute("INSERT INTO tasks (task_name, task_done) VALUES (?, ?)", (description, False))
        self.conn.commit()

    def view_tasks(self):
        if not self.tasks:
            print("📭 No tasks found.")
        else:
            for idx, task in enumerate(self.tasks, 1):
                status = "✅" if task.completed else "❌"
                print(f"{idx}. {task.description} [{status}]")
            c.execute("SELECT * FROM tasks")
            print(c.fetchall())

    def mark_task_complete(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks[index].mark_complete()
            print("🎉 Task marked as complete!")
            c.execute("UPDATE tasks SET task_done = ? WHERE task_name = ?", (True, self.tasks[index].description))
            conn.commit()

        else:
            print("⚠️ Invalid task number.")
            
    def delete_task(self, index):
        if 0 <= index < len(self.tasks):
            deleted = self.tasks.pop(index)
            print(f"🗑️ Deleted: {deleted.description}")
            c.execute("DELETE FROM tasks WHERE task_name = 'deleted.description'")
            conn.commit()

        else:
            print("⚠️ Invalid task number.")
    def deleteAll_task(self):
        self.tasks = []
        c.execute("DELETE FROM tasks")
        conn.commit()




def main():
    manager = TaskManager()

    while True:
        print("\n--- Todo Manager ---")
        print("1. Add task")
        print("2. View tasks")
        print("3. Mark task complete")
        print("4. Delete task")
        print("5. Delete All tasks")
        print("6. Exit")

        choice = input("Choose an option: ")

        if choice == '1':
            desc = input("Enter task description: ")
            manager.add_task(desc)
        elif choice == '2':
            manager.view_tasks()
        elif choice == '3':
            index = int(input("Enter task number to mark complete: ")) - 1
            manager.mark_task_complete(index)
        elif choice == '4':
            index = int(input("Enter task number to delete: ")) - 1
            manager.delete_task(index)
        elif choice == '5':
            manager.deleteAll_task()
        elif choice == '6':
            print("👋 Bye!")
            break
        else:
            print("⚠️ Invalid option. Try again.")


if __name__ == "__main__":
    main()
