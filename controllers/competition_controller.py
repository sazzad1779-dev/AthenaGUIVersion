import requests
from dotenv import load_dotenv, dotenv_values
from utils.helpers import get_path
import os

load_dotenv()

def get_comp(api_key):
    env_vars = dotenv_values(get_path(".env"))
    url = env_vars.get('GET_COMPETITION_ULR')
    p = {}
    header = {
        'Authorization': f'Bearer {api_key}',
        'Content-Type': 'application/json'
    }
    try:
        response = requests.post(url, json=p, headers=header)
        response.raise_for_status()
        ow, cw = [], []
        for comp in response.json()['competitions']:
            
            if comp['participated'] : #comp['category'] == 'weekly' and 
                cw.append(comp)
            elif comp['status'] == 'upcoming' or comp['status'] == 'ongoing': #comp['category'] == 'weekly' and 
                ow.append(comp)
        return ow, cw 
    except requests.RequestException as e:
        print(f'Request fail: {e}')
    
    except ValueError as ve:
        print(f'config error: {ve}')
    
    except Exception as general_error:
        print(f'An unexpected error occured: {general_error}')

    return None, None, None, None