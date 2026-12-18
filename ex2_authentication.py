# Lab 3 - Exercise 2 : password, OTP and MFA
import hashlib
import hmac
import secrets

ITERATIONS = 600000
database = {}

def create_user(username, password):
    salt = secrets.token_bytes(16)
    h = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, ITERATIONS)
    database[username] = (salt, h)   # password itself is not saved

def verify_password(username, password):
    if username not in database:
        return False
    salt, stored = database[username]
    new_hash = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, ITERATIONS)
    return hmac.compare_digest(stored, new_hash)

class OTP:
    def __init__(self):
        # 000000 to 999999
        self.code = f"{secrets.randbelow(1000000):06d}"
        self.used = False
        self.attempts = 0

    def verify(self, entered):
        if self.used or self.attempts >= 3:
            return False
        self.attempts += 1
        if hmac.compare_digest(self.code.encode(), entered.encode()):
            self.used = True
            return True
        return False

def login():
    username = input("Username: ")
    password = input("Password: ")
    pwd_ok = verify_password(username, password)

    # the code is sent even if the password is wrong, so that
    # the three test cases of the lab can be tried
    otp = OTP()
    print("[SMS simulation] your code is:", otp.code)
    otp_ok = False
    while otp.attempts < 3 and not otp_ok:
        otp_ok = otp.verify(input("Enter code: "))
        if not otp_ok:
            print("wrong code, attempts left:", 3 - otp.attempts)

    if pwd_ok and otp_ok:
        print("Authentication SUCCESS")
    else:
        print("Authentication FAILED")

    if otp_ok:
        print("Trying the same code again:", "accepted" if otp.verify(otp.code) else "rejected")

if __name__ == "__main__":
    create_user("student1", "Test-Pass-123")   # fake test password
    print("correct password:", verify_password("student1", "Test-Pass-123"))
    print("wrong password  :", verify_password("student1", "hello123"))
    while True:
        login()
        if input("Try again? (y/n): ").lower() != "y":
            break
