import json
import os

user_list = []

def load_users(filename):
    """
    A function to load users from json
    
    :param filename: address of the file
    """
    if not os.path.exists(filename):
        return []
    with open(filename, "r") as file:
        return json.load(file)

def save_users(users, filename):
    """
    A function to save users
    
    :param users: users list.
    :param filename: address of the file.
    """
    with open(filename, "w") as file:
        json.dump(users, file, indent=4)

