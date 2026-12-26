import json
import sys
from pathlib import Path

DATA_FILE = Path(__file__).with_name("tasks.json")


def print_usage():
    print("Commands:")
    print("  list              show every task")
    print("  add <title>       add a new task")
    print("  done <number>     mark a task as finished")


def load_tasks():
    if DATA_FILE.exists():
        try:
            with DATA_FILE.open("r", encoding="utf-8") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            print("Warning: Could not read tasks.json. Starting empty.")
            return []
    return []


def save_tasks(tasks):
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4)


def main(args):
    tasks = load_tasks()

    if not args:
        print_usage()
        return

    command = args[0]

    if command == "list":
        if not tasks:
            print("Your to-do list is empty.")
        else:
            for i, task in enumerate(tasks, start=1):
                status = "[x]" if task.get("completed",False) else "[ ]"
                print(f"{i}. {status} {task['title']}")

    elif command == "add":
        title = " ".join(args[1:]).strip()

        if not title:
            print("Error: Task title cannot be blank.")
            return

        tasks.append({
            "title": title,
            "completed": False
        })

        save_tasks(tasks)
        print("Task added successfully!")

    elif command == "done":
        if len(args) < 2:
            print("Error: Please provide a task number.")
            return

        try:
            number = int(args[1])
        except ValueError:
            print("Error: Task number must be numeric.")
            return

        if number < 1 or number > len(tasks):
            print("Error: Task number is outside the list.")
            return

        tasks[number - 1]["completed"] = True
        save_tasks(tasks)

        print("Task completed successfully!")

    else:
        print("Unknown command:", command)
        print_usage()


if __name__ == "__main__":
    main(sys.argv[1:])