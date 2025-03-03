from dotenv import load_dotenv, set_key
import os
from utils.helpers import get_media_path, get_path




load_dotenv()


def update_env_variable(key, value):
    env_file = get_path(".env")
    
    if not value:
        value = 'None'
    set_key(env_file, key, value)
    os.environ[key] = value
    

def remove_user_image():
    image_name = 'user.jpg'
    image_filename = get_media_path(image_name)
    if os.path.exists(image_filename):
        os.remove(image_filename)


def main():
    update_env_variable("API_KEY", None)
    update_env_variable("USER_NAME", None)
    update_env_variable("USER_EMAIL", None)
    update_env_variable("ACCOUNT_INFO", None)
    remove_user_image()
