import hashlib

USERS = {"rina": hashlib.sha256(b"tea-and-rain").hexdigest()}


def password_ok(name, password):
    return USERS.get(name) == hashlib.sha256(password.encode()).hexdigest()
