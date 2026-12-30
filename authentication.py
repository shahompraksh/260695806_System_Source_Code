"""Validate login details and lock access after repeated failed attempts."""

import time


class Authentication:
    """Check one configured username and password and enforce a timed lockout.

    After the maximum number of consecutive failed attempts, authentication
    is rejected until the lockout deadline passes.
    """

    def __init__(self):
        """Initialize credentials, attempt limits, and lockout tracking.

        The current accepted credentials are stored on this object. The
        account starts unlocked with zero failed attempts.
        """
        self.username = "user123"
        self.password = "Givemetheykey123"
        self.max_attempts = 3
        self.lockout_duration = 300
        self.failed_attempts = 0
        self.locked_until = None

    def authenticate(self, username, password):
        """Check credentials and return whether login is allowed.

        An active lockout rejects every attempt before checking credentials.
        Once its deadline passes, the lockout and failure count are cleared.
        A valid login also clears the failure count. An invalid login adds
        one failure and starts a timed lockout upon reaching the limit.

        Args:
            username: Username entered by the user.
            password: Password entered by the user.

        Returns:
            True for valid credentials when no lockout is active; otherwise
            False. A status message is printed for each attempt.
        """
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
        """Return the lockout time remaining in whole seconds, rounded up.

        The value is calculated from the monotonic clock, so changes to the
        system clock do not affect it. Return zero when there is no active
        lockout or the deadline has already passed.
        """
        if self.locked_until is None:
            return 0

        remaining = self.locked_until - time.monotonic()
        return max(0, int(remaining + 0.999))
