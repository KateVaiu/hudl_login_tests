from enum import StrEnum

__all__ = ["ErrorText"]

class ErrorText(StrEnum):
    """Canonical UI strings used in assertions (en-US)."""
    INVALID_EMAIL = "Enter a valid email."
    EMPTY_PASSWORD = "Enter your password."
    INVALID_CREDENTIALS = "Your email or password is incorrect. Try again."