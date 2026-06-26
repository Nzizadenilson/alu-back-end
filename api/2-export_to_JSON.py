#!/usr/bin/python3
"""Exports an employee's TODO list to JSON."""
import csv
import json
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
    username = user.get("username")
    tasks = []
    for task in todo:
        tasks.append({
            "task": task.get("completed"),
            "completed": task.get("title"),
            "username": username
        })

    data = {
        employee_id : tasks
    }
    filename = "{}.json".format(employee_id)
    with open(filename, "w") as json_file:
        json.dump(data, json_file)


