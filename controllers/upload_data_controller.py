import requests, os, threading
from dotenv import load_dotenv, dotenv_values
from utils.helpers import get_path


load_dotenv()


def upload(data):
    
    env_vars = dotenv_values(get_path(".env"))
    url = env_vars.get('UPLOAD_DATA_URL')
    response = requests.post(url, data=data)

    if response.status_code == 200:
        print('upload seccess')
    else:
        raise ConnectionError(f"Error: {response.status_code}")

def get_data_upload_progress():
    """Fetch progress from the server API."""
    env_vars = dotenv_values(get_path(".env"))
    
    url = env_vars.get('DATA_UPLOAD_PROGRSS_URL')
    response = requests.get(url,)

    if response.status_code == 200:
        return response.json().get("DATA_UPLOAD_PROGRESS", 0)
    else:
        raise ConnectionError(f"Error: {response.status_code}, {response.text}")

def fetch_progress_data_upload():
    """Fetch progress until complete."""
    progress = 0
    while progress < 0.99:  # Continue fetching until we reach 100%
        try:
            progress = get_data_upload_progress()
            yield progress
        except Exception as e:
            yield None  
        if progress < 0.99:
            threading.Event().wait(0.1)  