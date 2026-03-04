import pandas as pd
from datetime import datetime
class PrivacyCompliance:
    def __init__(self):
        self.last_review = None\n    def log_activity(self, event_time=datetime.now(), activity='Privacy Compliance Checkpoint'):\n        print(f'Tracking privacy compliance related activities on {event_time.strftime('%Y-%m-%d %H:%M:%S')}')\n    def set_last_review_date(self, date):\n        self.last_review = pd.to_datetime(date)\n    def get_last_review_date(self):
        return self.last_review
