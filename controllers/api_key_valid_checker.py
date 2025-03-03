import requests
from dotenv import dotenv_values, load_dotenv
from utils.helpers import get_path

def main():
    load_dotenv()
    env_vars = dotenv_values(get_path('.env'))
    api_key = env_vars.get('API_KEY')
    url = env_vars.get('IS_VALID_USER_API')

    headers = {
        'Authorization': f'Bearer {api_key}',
    }

    try: 
        response = requests.post(url, headers=headers)
        response.raise_for_status()
        return True
    
    except requests.RequestException as e:
        print('Sassion API Key Invalid')
    
    return False

