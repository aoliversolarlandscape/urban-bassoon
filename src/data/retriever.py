from datetime import datetime
from typing import List

class AuditDataRetriever:
    """

   {endpoint}/audits?$filter={field=value}

    {
        "_regardingobjectid_value": null,
        "operation": 2,
        "createdon": "2024-11-19T10:45:12.345Z",
        "auditid": "a123b456-c789-4def-9012-3456789abcde",
        "_objectid_value": "12345678-9abc-def0-1234-56789abcdef0",
        "action": 2,
        "useradditionalinfo": null,
        "objecttypecode": "cr057_project",
        "_callinguserid_value": null,
        "additionalinfo": null,
        "transactionid": "abcdef12-3456-7890-abcd-ef1234567890",
        "versionnumber": 638999999999999999,
        "_userid_value": "fedcba98-7654-3210-fedc-ba9876543210",
        "changedata": "{\"changedAttributes\":[{\"logicalName\":\"cr057_pto_approved\",\"oldValue\":\"01/15/2024 09:30:45\",\"newValue\":\"11/19/2024 10:44:58\"}]}",
        "attributemask": "625",
        "timetoliveinseconds": -1
    }


    """

    def __init__(self, environment: str) -> None:
        pass

    def get_changed_data(
        self,
        table: Table,
        field_name: str,
        changed_on: datetime,
        old_value_filtering_conditions: str,
        new_value_filtering_conditions: str,
    ) -> List[tuple[str, str]]:
        return [("","")]
