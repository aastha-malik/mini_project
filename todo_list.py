# todo_cli.py

tasks = []  # empty list to hold all tasks

def show_menu():
    print("\n=== TODO CLI APP ===")
    print("1. Add Task")
    print("2. Show Tasks")
    print("3. Remove Task")
    print("4. Exit")

while True:
    show_menu()
    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        task = input("Enter task: ")
        tasks.append(task)
        print("✅ Task added!")

    elif choice == "2":
        print("\n📝 Your Tasks:")
        if not tasks:
            print("No tasks yet!")
        else:
            for idx, task in enumerate(tasks, start=1):
                print(f"{idx}. {task}")

    elif choice == "3":
        num = int(input("Enter task number to remove: "))
        if 1 <= num <= len(tasks):
            removed = tasks.pop(num - 1)
            print(f"❌ Removed: {removed}")
        else:
            print("⚠️ Invalid task number.")

    elif choice == "4":
        print("👋 Exiting the app. Bye!")
        break

    else:
        print("⚠️ Invalid choice. Try again.")
