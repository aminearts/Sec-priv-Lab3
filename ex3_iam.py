# Lab 3 - Exercise 3 : small IAM application
from datetime import datetime

roles = {
    "Student": ["view_courses", "submit_assignment", "view_grades"],
    "Teacher": ["view_courses", "view_grades", "edit_grades"],
    "Administrator": ["view_courses", "manage_users"],
}
users = {}
audit_log = []

def log(msg):
    audit_log.append(datetime.now().strftime("%Y-%m-%d %H:%M:%S") + "  " + msg)

def create_user(uid, role):
    if uid == "" or uid in users:
        print("Error: ID empty or already used")
    elif role not in roles:
        print("Error: invalid role")
    else:
        users[uid] = {"role": role, "department": "", "status": "active"}
        log(f"CREATE {uid} role={role}")
        print("User created")

def change_role(uid, role):
    if uid not in users:
        print("Error: unknown user")
    elif role not in roles:
        print("Error: invalid role")
    else:
        old = users[uid]["role"]
        users[uid]["role"] = role
        log(f"ROLE {uid}: {old} -> {role}")
        print("Role changed")

def get_permissions(uid):
    if uid not in users or users[uid]["status"] != "active":
        return []
    return roles[users[uid]["role"]]

def display_permissions(uid):
    if uid not in users:
        print("Error: unknown user")
    elif users[uid]["status"] != "active":
        print("Access denied: account is", users[uid]["status"])
    else:
        print(users[uid]["role"], ":", ", ".join(get_permissions(uid)))

def update_user(uid, field, value):
    if uid not in users:
        print("Error: unknown user")
    elif field not in ("department", "status"):
        print("Error: you can only change department or status")
    elif field == "status" and value not in ("active", "suspended"):
        print("Error: status must be active or suspended")
    elif users[uid]["status"] == "deactivated" and field == "status":
        print("Error: account is deactivated")
    else:
        users[uid][field] = value
        log(f"UPDATE {uid} {field}={value}")
        print("Updated")

def deactivate(uid):
    if uid not in users:
        print("Error: unknown user")
    else:
        users[uid]["status"] = "deactivated"
        log(f"DEACTIVATE {uid}")
        print("Account deactivated")

def show_log():
    for line in audit_log:
        print(line)

def menu():
    while True:
        print("\n1.Create user  2.Change role  3.Permissions")
        print("4.Update info  5.Deactivate   6.Audit log   0.Exit")
        choice = input("Choice: ").strip()
        if choice == "0":
            break
        elif choice == "6":
            show_log()
        elif choice in ("1", "2", "3", "4", "5"):
            uid = input("User ID: ").strip()
            if choice == "1":
                create_user(uid, input("Role: ").strip())
            elif choice == "2":
                change_role(uid, input("New role: ").strip())
            elif choice == "3":
                display_permissions(uid)
            elif choice == "4":
                update_user(uid, input("Field (department/status): ").strip(), input("Value: ").strip())
            else:
                deactivate(uid)
        else:
            print("Invalid choice")

if __name__ == "__main__":
    # test users
    create_user("u001", "Student")
    create_user("u002", "Teacher")
    create_user("u003", "Administrator")
    create_user("u004", "Student")
    menu()
