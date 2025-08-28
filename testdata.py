import os, secrets, string
def random_wrong_password(valid: str | None = None) -> str:
    alphabet = string.ascii_letters + string.digits
    while True:
        cand = "Wrong_" + "".join(secrets.choice(alphabet) for _ in range(10))
        if not valid or cand != valid:
            return cand