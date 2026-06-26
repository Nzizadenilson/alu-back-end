#!/usr/bin/python3
"""Exports all employees' TODO lists to JSON."""
import json
import requests
if __name__ == "__main__":
    users = requests.get("https://jsonplaceholder.typicode.com/users").json()
    todo = requests.get("https://jsonplaceholder.typicode.com/todos").json()
    data = {}

    for user in users:
        user_id = str(user.get("id"))
        username = user.get("username")
        tasks = []

        for task in todo:
            if task.get("userID") == int(user_id):
                tasks.append({
                    "username":username,
                    "task":task.get("title"),
                    "completed":task.get("completed")
                })

        data[user_id] = tasks
    with open("todo_all_employees.json", "w") as json_file:
        json.dump(data, json_file)



