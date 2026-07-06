import base64
from random import randint


def generate_id(username: str) -> list[str]:
    if not username or not username.strip():
        raise ValueError("Username cannot be empty")

    uid = base64.b64encode(username.encode()).decode()
    raw_id = f"{username}{randint(100, 999)}"
    wid = base64.urlsafe_b64encode(raw_id.encode()).decode()

    return [uid, wid]
