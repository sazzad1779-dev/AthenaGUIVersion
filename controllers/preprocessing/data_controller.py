import requests
import os
from dotenv import load_dotenv, dotenv_values
from utils.helpers import get_path


load_dotenv()

class DataController:
    def __init__(self, api_key):
        """Initialize with API key and URLs."""
        self.api_key = api_key
        env_vars = dotenv_values(get_path(".env"))
        self.processing_url = env_vars.get("PROCESSING_URL") 
       

    def read_file_content(self, file_path):
        """Read and return the content of the file."""
        try:
            with open(file_path, 'r') as f:
                return f.read()
        except FileNotFoundError:
            raise ValueError(f"Error: File '{file_path}' not found.")

    def send_file_content(self, file_content):
        """Send the file content to the processing endpoint."""
        data = {'file_content': file_content, 'api_key': self.api_key}
        response = requests.post(self.processing_url, data=data)

        if response.status_code == 200:
            return response.json()
        else:
            raise ConnectionError(f"Error: {response.status_code}, {response.text}")

    def post_data(self, file_path):
        """Post the file and return the file URL."""
        file_content = self.read_file_content(file_path)
        response_data = self.send_file_content(file_content)
        file_url = response_data.get("file_url")

        if file_url:
            return file_url
        else:
            raise ValueError("No file URL provided in the response.")
