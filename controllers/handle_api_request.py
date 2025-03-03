import requests
from requests.exceptions import HTTPError, RequestException, Timeout
from dotenv import load_dotenv, set_key, dotenv_values
import os
from utils.helpers import get_path

load_dotenv()

def save_info_in_dotenv(variable='API_KEY', value=""):
    env_path = get_path(".env")
    if not value:
        value = 'None'
    set_key(env_path, variable, value)
    os.environ[variable] = value

def handle_post_request(API_NAME, data=None, file_path=None, timeout=10):
    """
    Handles a POST request to the given api_url with the provided data and headers.
    Checks for errors and returns the status if an error occurs, or the response content if successful.

    :param API_NAME: The environment variable name for the API URL.
    :param data: The data to send in the POST request (default is None).
    :param file_path: The path of the file to be uploaded (default is None).
    :param timeout: The timeout in seconds for the request (default is 10 seconds).
    :return: A dictionary containing the status and either the response data or error message.
    """
    load_dotenv()
    try:
        env_vars = dotenv_values(get_path(".env"))
        session_token = env_vars.get("API_KEY")
        api_url = env_vars.get(API_NAME)
        if session_token is None:
            print("Session is not created.")
            return 0
        else:
            SESSION_TOKEN = session_token

        headers = {
            "Authorization": f"Bearer {SESSION_TOKEN}"
        }

        if file_path and os.path.exists(file_path):
            with open(file_path, 'rb') as file:
                files = {'file': file}
                response = requests.post(api_url, files=files, headers=headers, timeout=timeout)
        elif data is None:
            response = requests.post(api_url, headers=headers, timeout=timeout)
        else:
            response = requests.post(api_url, json=data, headers=headers, timeout=timeout)
        response.raise_for_status()

        return {
            "status": "success",
            "data": response.json()
        }
    except Timeout:
        # Handle timeout errors specifically
        return {
            "status": "error",
            "message": "Request timed out. Please try again later."
        }
    except HTTPError as http_err:
        return {
            "status": "error",
            "message": f"HTTP error occurred: {http_err}"
        }
    except RequestException as req_err:
        return {
            "status": "error",
            "message": f"Request error occurred: {req_err}"
        }
    except Exception as err:
        return {
            "status": "error",
            "message": f"An error occurred: {err}"
        }

# Example usage
# if __name__ == "__main__":
#     API_NAME = "EXISTS_LOGIN_URL"
#     payload = {"email": "sazzad@devolvedai.com"}
#     response = handle_post_request(API_NAME=API_NAME, data=payload)
#     print(response)
