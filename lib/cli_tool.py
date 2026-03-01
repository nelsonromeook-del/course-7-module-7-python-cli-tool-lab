# lib/cli_tool.py

import argparse
from .models import Task, User  # This is the corrected import

# Global dictionary to store users and their tasks
users = {}

# Implement function to add a task for a user
def add_task(args):
    # Check if the user exists, if not, create one
    user = users.get(args.user) or User(args.user)
    users[args.user] = user

    # Create new task
    task = Task(args.title)

    # Add task to user
    user.add_task(task)

# Implement function to mark a task as complete
def complete_task(args):
    # Look up user
    user = users.get(args.user)
    if user:
        for task in user.tasks:
            if task.title == args.title:
                task.complete()
                return
        print("❌ Task not found.")
    else:
        print("❌ User not found.")

# CLI entry point
def main():
    parser = argparse.ArgumentParser(description="Task Manager CLI")
    subparsers = parser.add_subparsers()

    # Add task command
    add_parser = subparsers.add_parser("add-task", help="Add a new task")
    add_parser.add_argument("user")
    add_parser.add_argument("title")
    add_parser.set_defaults(func=add_task)

    # Complete task command
    complete_parser = subparsers.add_parser("complete-task", help="Complete a task")
    complete_parser.add_argument("user")
    complete_parser.add_argument("title")
    complete_parser.set_defaults(func=complete_task)

    args = parser.parse_args()
    if hasattr(args, "func"):
        args.func(args)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()