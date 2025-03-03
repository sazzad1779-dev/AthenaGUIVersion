import os, requests
from dotenv import load_dotenv, dotenv_values
from requests.exceptions import RequestException
from utils.helpers import get_path
load_dotenv()


def get_data(token = None):
    load_dotenv()
    env_vars = dotenv_values(get_path(".env"))
    key = env_vars.get("API_KEY")
    session_token = token if token is not None else key
    url = env_vars.get('DASHBOARD_DATA_URL')
    payload = {}
    headers = {
        'Authorization': f"Bearer {session_token}",
        'Content-Type': 'application/json'
    }

    try:
        response = requests.post(url, json=payload, headers=headers)

        # Check the status and print the response
        response.raise_for_status()
        
        return response.json()['data']

    except RequestException as e:
        print(f"Request failed: {e}")

    except ValueError as ve:
        print(f"Configuration error: {ve}")

    except Exception as general_error:
        print(f"An unexpected error occurred in dashboard controller: {general_error}")