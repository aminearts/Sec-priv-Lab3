# Lab 3 - Exercise 1 : DAC, RBAC, MAC, ABAC
from datetime import time

# ---------- DAC ----------
users = ["alice", "bob", "charlie"]
resources = {"grades.txt": {"owner": "alice", "acl": {}}}

def grant_access(owner, resource, user, permission):
    if resource not in resources or user not in users:
        print("unknown resource or user")
        return False
    if resources[resource]["owner"] != owner:
        print(owner, "is not the owner, cannot grant")
        return False
    if permission not in ("read", "write"):
        print("bad permission")
        return False
    resources[resource]["acl"].setdefault(user, set()).add(permission)
    return True

def check_dac_access(user, resource, permission):
    res = resources.get(resource)
    if res is None:
        return False
    if res["owner"] == user:   # owner can do everything
        return True
    return permission in res["acl"].get(user, set())

# ---------- RBAC ----------
role_perms = {
    "Student": {"view_courses", "submit_assignment", "view_grades"},
    "Teacher": {"view_courses", "view_grades", "edit_grades"},
    "Administrator": {"view_courses", "manage_users"},
}
user_roles = {"alice": "Teacher", "bob": "Student", "charlie": "Administrator"}

def check_rbac_access(user, permission):
    role = user_roles.get(user)
    return permission in role_perms.get(role, set())

# ---------- MAC ----------
levels = {"Public": 1, "Confidential": 2, "Restricted": 3}
labels = {"course_material": "Public", "grades": "Confidential", "exam_doc": "Restricted"}
clearance = {"alice": "Restricted", "bob": "Public", "charlie": "Confidential"}

def check_mac_access(user, resource):
    if user not in clearance or resource not in labels:
        return False
    return levels[clearance[user]] >= levels[labels[resource]]

# ---------- ABAC ----------
attributes = {
    "alice": {"role": "Teacher", "department": "Computer Science"},
    "bob": {"role": "Student", "department": "Computer Science"},
    "david": {"role": "Teacher", "department": "Mathematics"},
}
user_roles["david"] = "Teacher"
role_perms["Teacher"].add("view_exam")   # so we can compare with ABAC

def check_abac_access(user, access_time):
    a = attributes.get(user)
    if a is None:
        return False
    return (a["role"] == "Teacher"
            and a["department"] == "Computer Science"
            and time(8, 0) <= access_time <= time(17, 0))

def show(ok):
    return "GRANTED" if ok else "DENIED"

if __name__ == "__main__":
    print("--- DAC ---")
    print("bob read before :", show(check_dac_access("bob", "grades.txt", "read")))
    grant_access("alice", "grades.txt", "bob", "read")
    print("bob read after  :", show(check_dac_access("bob", "grades.txt", "read")))
    print("bob write       :", show(check_dac_access("bob", "grades.txt", "write")))
    grant_access("charlie", "grades.txt", "charlie", "read")
    print("charlie read    :", show(check_dac_access("charlie", "grades.txt", "read")))

    print("--- RBAC ---")
    print("student edit_grades :", show(check_rbac_access("bob", "edit_grades")))
    print("teacher view_grades :", show(check_rbac_access("alice", "view_grades")))

    print("--- MAC ---")
    for u in users:
        for r in labels:
            print(u, r, show(check_mac_access(u, r)))

    print("--- RBAC vs ABAC (exam document) ---")
    for u, t in [("alice", time(10, 0)), ("david", time(10, 0)), ("alice", time(22, 0))]:
        print(u, t.strftime("%H:%M"),
              "RBAC:", show(check_rbac_access(u, "view_exam")),
              "ABAC:", show(check_abac_access(u, t)))
