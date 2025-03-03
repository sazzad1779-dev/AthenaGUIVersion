import requests
import os
import threading
from dotenv import load_dotenv, dotenv_values
from utils.helpers import get_path


load_dotenv()

class ProgressController:
    def __init__(self):
        """Initialize with URLs and API key."""
        env_vars = dotenv_values(get_path(".env"))
        self.progress_url = env_vars.get("PREPROCESSING_PROGRESS_API_URL")

    def get_preprocessing_progress(self, file_identifier):
        """Fetch progress from the server API."""
        response = requests.get(self.progress_url,)

        if response.status_code == 200:
            return response.json().get("PREPROCESSING_PROGRESS", 0)
        else:
            raise ConnectionError(f"Error: {response.status_code}")

    def fetch_progress(self, file_identifier):
        """Fetch progress until complete."""
        progress = 0
        while progress < 0.99:  # Continue fetching until we reach 100%
            try:
                progress = self.get_preprocessing_progress(file_identifier)
                yield progress
            except Exception as e:
                yield None  
            if progress < 0.99:
                threading.Event().wait(0.1)  
