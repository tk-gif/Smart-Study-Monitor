import csv
import os
from datetime import datetime


class StudyLogger:

    def __init__(self):
        self.filename = "study_sessions.csv"

        if not os.path.exists(self.filename):
            with open(self.filename, "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow([
                    "Date",
                    "Duration (seconds)"
                ])

    def save_session(self, duration):

        with open(self.filename, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                duration
            ])