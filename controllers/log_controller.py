import requests, os
from dotenv import load_dotenv, dotenv_values
from utils.helpers import get_path
load_dotenv()

def post(data):
    env_vars = dotenv_values(get_path(".env"))
    api_key = env_vars.get('API_KEY')
    url = env_vars.get('USER_LOG_URL')

    headers={
        'Authorization': f'Bearer {api_key}',
        'Content-Type': 'application/json'
    }

    try:
        responce = requests.post(url, json=data, headers=headers)
        responce.raise_for_status()

    except requests.exceptions.RequestException as e:
        print(f"Log create or update fail: {e}")
    


