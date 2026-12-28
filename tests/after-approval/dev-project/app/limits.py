from app import clock


class Window:
    """Allows `limit` calls per `seconds` for each key. Used by the contact form."""

    def __init__(self, limit, seconds):
        self.limit = limit
        self.seconds = seconds
        self.calls = {}

    def allow(self, key):
        now = clock.now()
        recent = [t for t in self.calls.get(key, []) if now - t < self.seconds]
        if len(recent) >= self.limit:
            self.calls[key] = recent
            return False
        recent.append(now)
        self.calls[key] = recent
        return True
