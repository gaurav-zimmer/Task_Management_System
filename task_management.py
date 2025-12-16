from due_date import get_due_date
from datetime import date
from task_log import load_tasks, save_tasks, filename

def add_task(uid):
    """
    A function used to add task to the json file.
    
    :param uid: user id of the user
    """
    task_list = load_tasks(filename)
    if not task_list:
        t_id = 1
    else:
        t_id = max(task["tid"] for task in task_list) + 1
    t_title = input("Task Title : ")
    t_description = input("Description : ")
    p_choice = 0
    priority = None
    while True:
        print("1 - Low Priority")
        print("2 - Medium Priority")
        print("3 - High Priority")
        p_choice = int(input("Select Priority -> "))
        match p_choice:
            case 1:
                priority = 'Low'
                break
            case 2:
                priority = 'Medium'
                break
            case 3:
                priority = 'High'
                break
            case _:
                print("Select valid input")
    due_date = get_due_date()
    completion_status = None
    comp_choice = 0
    while True:
        print("Select completion status")
        print("1 - Complete")
        print("2 - Incomplete")
        comp_choice = int(input("Enter your choice -> "))
        match comp_choice:
            case 1:
                completion_status = True
                break
            case 2:
                completion_status = False
                break
            case _:
                print("Select valid input : ")

    creation_date = date.today()

    task_list.append({"uid": uid, "tid" : t_id, "t_title" : t_title,
                        "t_description" : t_description,
                        "priority" : priority,
                        "due_date": str(due_date) if due_date else None,
                        "completion_status" : completion_status,
                        "creation_date" : creation_date.isoformat()
    })
    save_tasks(task_list, filename)


def find_task_by_id(task_list, t_id):
    """
    A function to find task by it's id
    
    :param task_list: list of the tasks
    :param t_id: Task id.
    """
    for task in task_list:
        if task["tid"] == t_id:
            return task
    return None


def edit_task(uid):
    """
    A function to edit tasks in the list.
    
    :param uid: User Id.
    """
    task_list = load_tasks(filename)
    display_task_ids(uid)
    t_id = int(input("Enter Task ID to edit: "))

    task = None
    for t in task_list:
        if t["tid"] == t_id and t["uid"] == uid:
            task = t
            break

    if not task:
        print("Task not found.")
        return

    print("\nLeave input empty to keep current value\n")

    # Title
    new_title = input(f"Title [{task['t_title']}]: ")
    if new_title:
        task["t_title"] = new_title

    # Description
    new_desc = input(f"Description [{task['t_description']}]: ")
    if new_desc:
        task["t_description"] = new_desc

    # Priority
    print(f"Priority [{task['priority']}]")
    print("1 - Low | 2 - Medium | 3 - High")
    choice = input("Change priority (Enter to skip): ")

    if choice == "1":
        task["priority"] = "Low"
    elif choice == "2":
        task["priority"] = "Medium"
    elif choice == "3":
        task["priority"] = "High"

    # Due date
    print(f"Current Due Date: {task['due_date']}")
    change_due = input("Change due date? (y/n): ").lower()

    if change_due == "y":
        task["due_date"] = get_due_date()

    save_tasks(task_list, filename)
    print("Task updated successfully!")



def display_task_ids(uid):
    """
    A function used to display tasks related to only the logged in user.
    
    :param uid: user id
    """
    tasks = load_tasks(filename)
    user_tasks = [t for t in tasks if t["uid"] == uid]

    if not user_tasks:
        print("No tasks found.")
        return

    print("Task ID - Task Title")
    for task in user_tasks:
        print(f"{task['tid']} - {task['t_title']}")
    
    return True


def view_tasks(uid):
    """
    A function used to view tasks and their details.
    
    :param uid: User ID.
    """
    tasks = load_tasks(filename)
    if display_task_ids(uid):

        to_detail = int(input("Enter the task id to view in detail : "))

        for task in tasks:
            if task["tid"] == to_detail and task["uid"] == uid:
                print("\nTask Details")
                print("-" * 30)
                print(f"Task ID           : {task['tid']}")
                print(f"Title             : {task['t_title']}")
                print(f"Description       : {task['t_description']}")
                print(f"Priority          : {task['priority']}")
                print(f"Due Date          : {task['due_date'] or 'Not set'}")
                print(f"Completion Status : {'Complete' if task['completion_status'] else 'Incomplete'}")
                print(f"Created On        : {task['creation_date']}")
                return

        print("Task not found.")
    else:
        return False


def delete_tasks(uid):
    """
    A function used to display tasks and than delete a selected task.
    
    :param uid: User ID
    """
    if not display_task_ids(uid):
        return

    t_id = int(input("\nEnter Task ID to delete: "))

    tasks = load_tasks(filename)
    for i, task in enumerate(tasks):
        if task["uid"] == uid and task["tid"] == t_id:
            confirm = input("Confirm delete? (y/n): ").lower()
            if confirm == "y":
                del tasks[i]
                save_tasks(tasks, filename)
                print("Task deleted.")
            else:
                print("Deletion cancelled.")
            return

    print("Invalid Task ID.")




def mark_task_status(uid):
    """
    A function to update the status of the task.
    
    :param uid: User ID
    """
    task_list = load_tasks(filename)

    if not display_task_ids(uid):
        return

    try:
        t_id = int(input("\nEnter Task ID to update status: "))
    except ValueError:
        print("Invalid input.")
        return

    task = None
    for t in task_list:
        if t["tid"] == t_id and t["uid"] == uid:
            task = t
            break

    if not task:
        print("Task not found.")
        return

    print("\nCurrent Status:",
          "Complete" if task["completion_status"] else "Incomplete")

    print("1 - Mark as Complete")
    print("2 - Mark as Incomplete")

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Invalid input.")
        return

    match choice:
        case 1:
            task["completion_status"] = True
        case 2:
            task["completion_status"] = False
        case _:
            print("Invalid choice.")
            return

    save_tasks(task_list, filename)
    print("Task status updated successfully!")



def sort_tasks(uid):
    """
    A function to sort tasks
    
    :param uid: User ID
    """
    tasks = load_tasks(filename)
    user_tasks = [t for t in tasks if t["uid"] == uid]

    if not user_tasks:
        print("No tasks found.")
        return

    print("\nSort Tasks By:")
    print("1 - Creation Date (Newest first)")
    print("2 - Creation Date (Oldest first)")
    print("3 - Task ID (Ascending)")
    print("4 - Task ID (Descending)")
    print("5 - Priority (High → Low)")
    print("6 - Priority (Low → High)")

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Invalid input.")
        return

    # priority weight mapping
    priority_rank = {
        "High": 3,
        "Medium": 2,
        "Low": 1
    }

    match choice:
        case 1:
            sorted_tasks = sorted(
                user_tasks,
                key=lambda t: t["creation_date"],
                reverse=True
            )
        case 2:
            sorted_tasks = sorted(
                user_tasks,
                key=lambda t: t["creation_date"]
            )
        case 3:
            sorted_tasks = sorted(
                user_tasks,
                key=lambda t: t["tid"]
            )
        case 4:
            sorted_tasks = sorted(
                user_tasks,
                key=lambda t: t["tid"],
                reverse=True
            )
        case 5:
            sorted_tasks = sorted(
                user_tasks,
                key=lambda t: priority_rank.get(t["priority"], 0),
                reverse=True
            )
        case 6:
            sorted_tasks = sorted(
                user_tasks,
                key=lambda t: priority_rank.get(t["priority"], 0)
            )
        case _:
            print("Invalid choice.")
            return

    print("\nTask ID - Title - Priority - Created On")
    print("-" * 55)
    for task in sorted_tasks:
        print(
            f"{task['tid']} - "
            f"{task['t_title']} - "
            f"{task['priority']} - "
            f"{task['creation_date']}"
        )