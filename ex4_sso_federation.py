# Lab 3 - Exercise 4 : SSO and federation (simulation only)
import hashlib
import hmac
import json
import secrets
import time

# ---------- SSO ----------
salt = secrets.token_bytes(16)

def hash_pwd(p):
    return hashlib.pbkdf2_hmac("sha256", p.encode(), salt, 600000)

idp_users = {"student1": hash_pwd("Test-Pass-123")}
sessions = {}

def idp_login(username, password, lifetime=300):
    if username in idp_users and hmac.compare_digest(idp_users[username], hash_pwd(password)):
        token = secrets.token_urlsafe(32)
        sessions[token] = {"user": username, "exp": time.time() + lifetime}
        return token
    return None

def check_token(token):
    s = sessions.get(token)
    if s is None or time.time() > s["exp"]:
        return None
    return s["user"]

def moodle(token):
    user = check_token(token)
    return f"Moodle: welcome {user}" if user else "Moodle: access denied"

def library_portal(token):
    user = check_token(token)
    return f"Library: welcome {user}" if user else "Library: access denied"

# ---------- Federation ----------
# shared key between the two universities (real systems use public key signatures)
KEY = secrets.token_bytes(32)
TRUSTED = ["idp.univ-a.example"]
SERVICE = "library.univ-b.example"

def sign(data):
    return hmac.new(KEY, json.dumps(data, sort_keys=True).encode(), hashlib.sha256).hexdigest()

def make_assertion(user, issuer="idp.univ-a.example", audience=SERVICE, lifetime=120):
    data = {"user": user, "issuer": issuer, "audience": audience, "exp": time.time() + lifetime}
    return data, sign(data)

def sp_validate(data, signature):
    if not hmac.compare_digest(signature, sign(data)):
        return "rejected: bad signature"
    if data["issuer"] not in TRUSTED:
        return "rejected: unknown issuer"
    if data["audience"] != SERVICE:
        return "rejected: wrong audience"
    if time.time() > data["exp"]:
        return "rejected: expired"
    return "accepted: " + data["user"]

if __name__ == "__main__":
    print("--- SSO ---")
    t = idp_login("student1", "Test-Pass-123")
    print(moodle(t))
    print(library_portal(t))
    print("no token     :", moodle(None))
    print("fake token   :", library_portal("abc123"))
    short = idp_login("student1", "Test-Pass-123", lifetime=1)
    time.sleep(2)
    print("expired token:", moodle(short))

    print("--- Federation ---")
    print("valid         :", sp_validate(*make_assertion("s.amine")))
    print("unknown issuer:", sp_validate(*make_assertion("s.amine", issuer="idp.evil.example")))
    print("bad audience  :", sp_validate(*make_assertion("s.amine", audience="moodle.univ-b.example")))
    print("expired       :", sp_validate(*make_assertion("s.amine", lifetime=-10)))
    data, sig = make_assertion("s.amine")
    data["user"] = "admin"
    print("modified      :", sp_validate(data, sig))
