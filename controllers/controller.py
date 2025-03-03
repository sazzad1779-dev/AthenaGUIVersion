# controllers/controller.py
import os
import math
import platform
import psutil
import shutil
import GPUtil
import speedtest
import requests, os
from dotenv import load_dotenv, dotenv_values
from config import ICONS
from utils.helpers import get_media_path
from utils.helpers import get_path
import json
load_dotenv()

class Controller:
    """Controller class to manage user information and application state."""

    def __init__(self):
        load_dotenv() 
        self.current_user = None
        self.active_button = None
        self.email = None
        self.file_path = None
        self.competition_id=None
        self.has_walletAddress = False
        self.walletAddress = None
        self.set_user_info()
        

    def set_user_info(self, name=None, email=None):
        """Set the user details after successful login."""
        env_vars = dotenv_values(get_path(".env"))
        self.current_user = {
            "Name": env_vars.get('USER_NAME'),
            "Email": env_vars.get('USER_EMAIL'),
            # "Phone": "+880123456789",
            # "Address": "Dhaka, Bangladesh",
            # "Description": "Software Developer at Devolved AI"
        }
    


    def extra_user_info_collect(self):
        """Collect extra user info using the API key."""
        
        env_vars = dotenv_values(get_path(".env"))
        api_key = env_vars.get('API_KEY')
        url = env_vars.get('PROFILE_URL')
        
        payload={}
        headers={
            'Authorization': f'Bearer {api_key}',
            'Content-Type': 'application/json'
        }

        # media_folder = 'media'
        image_name = 'user.jpg'
        image_filename = get_media_path(image_name)


        try:
            response = requests.post(url, json=payload, headers=headers)
            response.raise_for_status()
            image_url = response.json()['info']['imageUrl']
            if not os.path.exists(image_filename[:-8]):
                os.makedirs(image_filename[:-8])
            try:
                response = requests.get(image_url)
                response.raise_for_status()
                with open(image_filename, 'wb') as f:
                    f.write(response.content)

            except requests.exceptions.RequestException as e:
                print(f"Failed to download the image: {e}")

                if os.path.exists(image_filename):
                    os.remove(image_filename)


        except RecursionError as e:
            print(f"Request failed: {e}")
            if os.path.exists(image_filename):
                    os.remove(image_filename)
        
        except ValueError as ve:
            print(f"Configuration error: {ve}")
            if os.path.exists(image_filename):
                    os.remove(image_filename)

        except Exception as general_error:
            print(f"An unexpected error occurred: {general_error}")
            if os.path.exists(image_filename):
                    os.remove(image_filename)

    def set_user_wallet(self):
        env_vars = dotenv_values(get_path(".env"))
        try:
            # Get ACCOUNT_INFO from env_vars and parse it as JSON
            address = json.loads(env_vars.get('ACCOUNT_INFO', '[]'))  # Provide '[]' as default in case ACCOUNT_INFO is missing
            # Access the address in the accountInfo list
            self.walletAddress = address["accountInfo"][0]["address"]
            self.has_walletAddress =True
            
        except (json.JSONDecodeError, KeyError, IndexError) as e:
            self.walletAddress = None
            self.has_walletAddress =False

    # def get_user_wallet(self):
    #     return self.walletAddress
    def get_has_walletAddress(self):
        return self.has_walletAddress

    def get_user_email(self):
        if self.current_user:
            return self.current_user.get("email", "Unknown User")
        return "Unknown User"
    def get_user_info(self):
        if self.current_user:
            return self.current_user
        return "Unknown User"
    
    def set_file_path(self, path):
        self.file_path = path

    def get_file_path(self,):
        return self.file_path
    def set_active_button_info(self, color='transparent', name=''):
        """Set the active button details (color and name)."""
        self.active_button = {
            "button_color": color,
            "button_name": name,
        }

    def get_active_button_info(self):
        """Return the current active button's color and name."""
        if self.active_button:
            # Return both color and name from the dictionary
            return self.active_button.get("button_color", ""), self.active_button.get("button_name", "")
        return "", ""  # Return empty values if no active button is set



    def get_directory_size(self,directory):
        """
        Calculate the total size of all files in the specified directory.
        
        Args:
            directory (str): The path to the directory.
        
        Returns:
            int: The total size of all files in the directory in bytes.
        """
        total_size = 0
        for dirpath, dirnames, filenames in os.walk(directory):
            for file in filenames:
                # Construct full file path
                file_path = os.path.join(dirpath, file)
                # Check if it's a file and not a symbolic link
                if os.path.isfile(file_path) and not os.path.islink(file_path):
                    total_size += os.path.getsize(file_path)
        return total_size
    
    def convert_size(self,size_bytes):
        """
        Convert a size in bytes to a human-readable format (KB, MB, GB, etc.).
        
        Args:
            size_bytes (int): The size in bytes.
        
        Returns:
            str: The size in a human-readable format.
        """
        if size_bytes == 0:
            return "0B"
        size_name = ("B", "KB", "MB", "GB", "TB", "PB", "EB", "ZB", "YB")
        i = int(math.floor(math.log(size_bytes, 1024)))
        p = math.pow(1024, i)
        s = round(size_bytes / p, 2)
        return f"{s} {size_name[i]}"
    
    def read_data_size(self,directory_path :str= ""):
        # Get the total size of the directory
        total_size = self.get_directory_size(directory_path)
        # Convert the size to a human-readable format
        readable_size = self.convert_size(total_size)
        return readable_size

    def get_system_info(self):
        """Gather system information."""
        system_info = {
            "OS": platform.system(),
            "OS Version": platform.version(),
            "Processor": platform.processor(),
            "Architecture": platform.architecture()[0],
            "RAM": f"{round(psutil.virtual_memory().total / (1024 ** 3), 2)} GB",
        }
        return system_info

    def get_cpu_info(self):
        """Get CPU information."""
        cpu_info = {
            "Physical Cores": psutil.cpu_count(logical=False),
            "Total Cores": psutil.cpu_count(logical=True),
            "Max Frequency": f"{psutil.cpu_freq().max:.2f}Mhz",
            "Current Frequency": f"{psutil.cpu_freq().current:.2f}Mhz",
            "CPU Usage": f"{psutil.cpu_percent(interval=1)}%",
        }
        return cpu_info

    def get_gpu_info(self):
        """Get GPU information using GPUtil."""
        gpus = GPUtil.getGPUs()
        gpu_info = []
        for gpu in gpus:
            gpu_info.append({
                "GPU Name": gpu.name,
                "GPU Load": f"{gpu.load * 100}%",
                "GPU Free Memory": f"{gpu.memoryFree}MB",
                "GPU Used Memory": f"{gpu.memoryUsed}MB",
                "GPU Total Memory": f"{gpu.memoryTotal}MB",
                "GPU Temperature": f"{gpu.temperature}°C",
            })
        return gpu_info

    def get_disk_space(self):
        """Get disk space information."""
        total, used, free = shutil.disk_usage("/")
        disk_info = {
            "Total Disk Space": f"{total // (2**30)} GB",
            "Used Disk Space": f"{used // (2**30)} GB",
            "Free Disk Space": f"{free // (2**30)} GB",
        }
        return disk_info

    def get_internet_speed(self):
        """Check internet speed using speedtest."""
        try:
            st = speedtest.Speedtest()
            download_speed = round(st.download() / 10**6, 2)  # Convert to Mbps
            upload_speed = round(st.upload() / 10**6, 2)  # Convert to Mbps
            ping = st.results.ping
            return {
                "Download Speed": f"{download_speed} Mbps",
                "Upload Speed": f"{upload_speed} Mbps",
                "Ping": f"{ping} ms",
            }
        except:
            return {"Internet Speed": "Unable to check"}

    def get_temperature_info(self):
        """Get CPU or GPU temperature (only available on some systems)."""
        temps = {}
        try:
            if hasattr(psutil, "sensors_temperatures"):
                temps = psutil.sensors_temperatures()
        except Exception as e:
            temps = {"Temperature": "Not Available"}

        return temps
