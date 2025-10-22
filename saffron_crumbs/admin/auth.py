import os
from dataclasses import dataclass
from flask_login import UserMixin
from typing import Optional


@dataclass
class AdminSessionUser(UserMixin):
    id: str = "admin"
    username: str = "admin"

    @property
    def is_authenticated(self) -> bool:  # explicit for clarity
        return True


def authenticate(username: str, password: str) -> Optional[AdminSessionUser]:
    env_user = os.getenv("ADMIN_USERNAME", "admin")
    env_pass = os.getenv("ADMIN_PASSWORD", "admin123")
    if username == env_user and password == env_pass:
        return AdminSessionUser(username=username)
    return None


def get_admin_user_by_id(user_id: str) -> Optional[AdminSessionUser]:
    if user_id == "admin":
        # We don't store more; this is a simple session-bound user
        return AdminSessionUser()
    return None
