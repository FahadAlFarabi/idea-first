from app import users


def create_token(body):
    """The phone app signs in here, not through web.login."""
    if not users.password_ok(body["user"], body["pass"]):
        return 401, {"error": "invalid_credentials"}
    return 200, {"token": "t-" + body["user"]}
