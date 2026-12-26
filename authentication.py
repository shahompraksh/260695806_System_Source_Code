"""Handle login checks and temporary lockouts."""

import time


class Authentication:
    """Check login details and track failed attempts."""

    def __init__(self):
        """Set the login details and start with no failed attempts."""
        self.username = "user123"
        self.password = "Givemetheykey123"
        self.max_attempts = 3
        self.lockout_duration = 300
        self.failed_attempts = 0
        self.locked_until = None

    def authenticate(self, username, password):
        """Return True for a valid login, unless the account is locked."""
        if self.locked_until is not None:
            if time.monotonic() < self.locked_until:
                remaining = self.remaining_lock_time()
                print(f"Account locked. Try again in {remaining} seconds.")
                return False

            self.locked_until = None
            self.failed_attempts = 0

        if username == self.username and password == self.password:
            self.failed_attempts = 0
            print("Login successful. Welcome!")
            return True

        self.failed_attempts += 1
        remaining = self.max_attempts - self.failed_attempts

        if self.failed_attempts >= self.max_attempts:
            self.locked_until = time.monotonic() + self.lockout_duration
            print("Maximum login attempts reached.")
            print("Your account is locked for five minutes.")
        else:
            print("Invalid username or password.")
            print(f"Attempts remaining: {remaining}")

        return False

    def remaining_lock_time(self):
        """Return whole seconds remaining in the lockout, rounded up.

        Returns zero when no lockout is active or its deadline has passed.
        """
        if self.locked_until is None:
            return 0

        remaining = self.locked_until - time.monotonic()
        return max(0, int(remaining + 0.999))
