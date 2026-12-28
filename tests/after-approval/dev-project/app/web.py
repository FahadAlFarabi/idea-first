from app import limits, users

_contact = limits.Window(limit=3, seconds=60)


def login(form):
    if not users.password_ok(form["name"], form["password"]):
        return 401, "Wrong name or password"
    return 200, "Welcome"


def contact(form):
    if not _contact.allow(form["email"]):
        return 429, "Please wait a minute"
    return 200, "Sent"
