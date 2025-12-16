from datetime import datetime

def get_due_date():
    due = input("Due date (optional, in YYYY-MM-DD format): ").strip()

    if due == "":
        return None   # optional field

    try:
        return datetime.strptime(due, "%Y-%m-%d").date()
    except ValueError:
        print("Invalid format. Please use YYYY-MM-DD.")
        return get_due_date()
