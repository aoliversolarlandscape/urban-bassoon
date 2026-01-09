from typing import List

from user.user import User


class Email:
    def __init__(
        self,
        environment: str,
        name: str,
        body: str,
        changed_data: List[tuple[str, str]],
        recipients: List[User],
    ) -> None:
        self.active = True
        pass

    def deactivate(self) -> None:
        self.active = False

    def activate(self) -> None:
        self.active = True
