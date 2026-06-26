#!/usr/bin/python3
"""Fetches and displays an employee's TODO list progress."""
import requests
import sys
if __name__ == "__main__":
    employee_id = sys.argv[1]
    user_url = "https://jsonplaceholder.typicode.com/users/{}".format(
            employee_id
            )
    todo_url = "https://jsonplaceholder.typicode.com/todos?userId={}".format(
            employee_id
            )
    user = requests.get(user_url).json()
    todo = requests.get(todo_url).json()
    employee_name = user.get("name")

    done_tasks = []
    for task in todo:
        if task.get("completed"):
            done_tasks.append(task)
    print("Employee {} is done with tasks({}/{}):".format(
        employee_name,
        len(done_tasks),
        len(todo)
    ))
    for task in done_tasks:
        print("\t {}".format(task.get("title")))


