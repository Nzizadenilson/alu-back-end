#!/usr/bin/python3
"""Fetches an employee's TODO list progress and display in a csv file."""
import csv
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

    filename = "{}.csv".format(employee_id)
    with open(filename, "w", newline = "") as csv_file:
        writer = csv.writer(csv_file, quoting=csv.QUOTE_ALL)
        for task in todo:
            writer.writerow([
                employee_id,
                employee_name,
                task.get("completed"),
                task.get("title)
          ])


