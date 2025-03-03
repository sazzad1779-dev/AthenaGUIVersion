import os
import requests
from dotenv import load_dotenv, dotenv_values
from utils.helpers import get_path
import json

load_dotenv()

def get_history_data():
    env_vars = dotenv_values(get_path(".env"))
    
    api_url = env_vars.get('HISTORY_URL')

    if not api_url:
        print("API URL not found in .env file.")
        return

    try:
        response = requests.get(api_url)

       
        if response.status_code == 200:
            r_data = response.json()
            data = []
            for d in r_data:
                data.append((d['competition_id'], d['competition_start_date'], d['competition_end_date'], d['competition_type'], d['experiment_date'], d['dataset_name'], d['accuracy_score'], d['benchmark']))
            return data
        else:
            print(f"Failed to retrieve data. Status code: {response.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")

    return None


def post_history_data(history_data):
    env_vars = dotenv_values(get_path(".env"))
    api_url = env_vars.get('HISTORY_URL')

    if not api_url:
        print("API URL not found in .env file.")
        return

    try:
        headers = {'Content-Type': 'application/json'}
        response = requests.post(api_url, headers=headers, json=history_data)
        if response.status_code == 201:
            return response.json()
        else:
            print(f"Failed to create history. Status code: {response.status_code}")
            print(f"Error: {response.text}")
    except requests.RequestException as e:
        print(f"An error occurred while creating history: {e}")
    return None