from typing import List

from user.user import User


class EmailSender:
    def __init__(self, environment: str) -> None:
        pass

    def send_email(self, email_body: str, recipients: List[str]) -> None:
        pass

    def get_default_body(self, environment: str) -> str:
        return ""

    def get_default_recipients(self, environment: str) -> List[User]:
        return [User("", "", "")]