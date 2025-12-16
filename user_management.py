from user_log import user_list, save_users, load_users

def signup():
    """
    A function used to add new user to the json file.
    """

    print("---- Sign Up ----")
    uid = input("Enter your user id : ")
    password = input("Enter your password : ")
    user_list = load_users("assets/users.json")
    user_list.append({uid : password})

    save_users(user_list, "assets/users.json")
    print("Signed Up Successfully!")
    login()



def login():
    """
    A function used to log in the user
    """
    print("---- Login ----")
    uid = input("Enter User ID : ")
    password = input("Enter your password : ")

    user_list = load_users("assets/users.json")

    for user in user_list:
        if uid in user:
            if user[uid] == password:
                return True, uid
            else:
                break

    print("Error in login. Check your uid or password.")
    return False, None

