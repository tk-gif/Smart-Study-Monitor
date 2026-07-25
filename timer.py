import time


class StudyTimer:

    def __init__(self):
        self.start_time = time.time()

    def get_seconds(self):
        return int(time.time() - self.start_time)

    def get_time(self):
        elapsed = self.get_seconds()

        hours = elapsed // 3600
        minutes = (elapsed % 3600) // 60
        seconds = elapsed % 60

        return f"{hours:02}:{minutes:02}:{seconds:02}"