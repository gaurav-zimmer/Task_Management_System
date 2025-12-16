import json
import os

filename = "assets/task_list.json"
task_list = []


def save_tasks(task, filename):
    """
    A function to save tasks to json file
    
    :param task: task list
    :param filename: address of the file
    """
    with open(filename, "w") as file:
        json.dump(task, file, indent=4)

def load_tasks(filename):
    """
    A function to load tasks from the file.
    
    :param filename: address of the file
    """
    if not os.path.exists(filename):
        return []
    if os.path.getsize(filename) == 0:
        return []  # file exists but is empty
    with open(filename, "r") as file:
        return json.load(file)
