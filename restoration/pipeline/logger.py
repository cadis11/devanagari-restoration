import csv
import os
from datetime import datetime
from restoration.config import LOG_FILE

class PipelineLogger:
    def __init__(self, log_file=LOG_FILE):
        self.log_file = log_file
        self._initialize_log()

    def _initialize_log(self):
        if not os.path.exists(self.log_file):
            with open(self.log_file, 'w', newline='') as f:
                writer = csv.writer(f)
                writer.writerow(['page_number', 'stage_name', 'operation_applied', 'timestamp', 'pass_fail'])

    def log(self, page_number, stage_name, operation_applied, status):
        """
        Logs an operation to the CSV file.
        :param page_number: The current page number being processed.
        :param stage_name: The name of the pipeline stage.
        :param operation_applied: A description of what was done.
        :param status: 'pass' or 'fail'.
        """
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(self.log_file, 'a', newline='') as f:
            writer = csv.writer(f)
            writer.writerow([page_number, stage_name, operation_applied, timestamp, status])
