from typing import List
from user.user import User
from data.table import Table

class ATCNotification:
    def __init__(
        self,
        environment: str,
        name: str,
        table: Table,
        field_name: str,
        old_value_filtering_conditions: str,
        new_value_filtering_conditions: str,
        cadence: str,  # daily, weekly, monthly
        recipients: List[User],
    ) -> None:
        self.active = True
        pass

    def deactivate(self) -> None:
        self.active = False

    def activate(self) -> None:
        self.active = True
