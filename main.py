from user_management import signup, login

from user_log import load_users, save_users

from task_management import add_task,edit_task,view_tasks,delete_tasks,mark_task_status,sort_tasks


filename = "assets/users.json"


users = load_users(filename)
save_users(users, filename)

uid = None
choice1 = 0
choice2 = 0
user_logged = False
while user_logged is False:
     print("Welcome, Please select one of the following options : ")
     print("1 - Sign up")
     print("2 - Log in")
     choice1 = int(input("Your choice -> "))
     match choice1:
        case 1:
            user_logged = signup()
        case 2:
            result = login()
            user_logged = result[0]
            uid = result[1]
        case _:
             print("Select valid input")

print(f"User {uid} Logged in Successfully!")

while user_logged is True:
    print("Select one of the following choices : ")
    print("1 - Add Task")
    print("2 - Edit Task")
    print("3 - View Task")
    print("4 - Delete Task")
    print("5 - Mark task status")
    print("6 - View sorted tasks")
    print("0 - Exit")

    choice2 = int(input("Your choice -> "))
    match choice2:
        case 1:
            add_task(uid)

        case 2:
            edit_task(uid)

        case 3:
            view_tasks(uid)

        case 4:
            delete_tasks(uid)

        case 5:
            mark_task_status(uid)

        case 6:
            sort_tasks(uid)

        case 0:
            exit()

        case _:
            print("Select valid input")




