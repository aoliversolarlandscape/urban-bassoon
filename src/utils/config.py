from typing import List
from atc.atc_notification import ATCNotification

def get_endpoint(environment: str) -> str:
    if environment == "dev":
        return "https://solarlandscape-dev.com/api/data/v9.2"
    if environment == "qa":
        return "https://solarlandscape-qa.com/api/data/v9.2"
    if environment == "prod":
        return "https://solarlandscape-prod.com/api/data/v9.2"
    return ""


def get_active_atc_notifications(environment: str) -> List[ATCNotification]:
    pass
