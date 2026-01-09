def main() -> None:
    '''
    Goals:
        1. Write a method to get and send all ATC emails
        2. Implement data_retriever.py
        3. How would you support notifications all going to a user based on department or title?
        4. Identify 2-3 ways this code base could be improved
    '''
from datetime import datetime
from utils.config import get_active_atc_notifications
from data.retriever import AuditDataRetriever
from email.email_sender import EmailSender

def get_and_send_all_atc_emails(environment: str):
  notifications = get_active_atc_notifications(environment)
  retriever = AuditDataRetriever(environment)
  sender = EmailSender(environment)

  sent_notifications = []
  
  for ntf in notifications:
    changed_data = retriever.get_changed_data(
      table = ntf.table,
      field=ntf.field_name,
      changed_on=datetime.now(),
      old_value_filtering_conditions=ntf.old_value_filtering_conditions,
      new_value_filtering_conditions=ntf.new_value_filtering_conditions
    )

    if not changed_data:
      continue
    
    body = (
      f"ATC notifications: {ntf.name}\n"
    )

def get_lockback_datetime(cadence: str)->
datetime:
  now = datetime.now
  if cadence ==