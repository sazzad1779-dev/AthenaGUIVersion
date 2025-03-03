import subprocess
import logging
import os

# Set up the logger
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

# Create a file handler for logging
log_file_path = os.path.join(os.path.expanduser('~'), 'Documents', 'athena_logs.log')
if not os.path.exists(os.path.dirname(log_file_path)):
    os.makedirs(os.path.dirname(log_file_path))

file_handler = logging.FileHandler(log_file_path, encoding='utf-8')
file_handler.setLevel(logging.DEBUG)

# Create a formatter and set it for the handler
formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
file_handler.setFormatter(formatter)

# Add the file handler to the logger
logger.addHandler(file_handler)

# Add a console handler (optional)
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.INFO)
console_handler.setFormatter(formatter)
logger.addHandler(console_handler)

# Function to check if Docker is installed, ensuring the correct environment path is used
def check_docker_installed():
    try:
        # Create a copy of the current environment variables and update the PATH for GUI apps
        env = os.environ.copy()
        env['PATH'] += os.pathsep + '/usr/local/bin' + os.pathsep + '/usr/bin'
        
        # Run the Docker version command
        subprocess.run(['docker', '--version'], check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env)
        logger.info("Docker is installed and accessible.")
        return True
    except subprocess.CalledProcessError:
        logger.error("Docker command failed.")
    except FileNotFoundError:
        logger.error("Docker executable not found. Ensure Docker is installed and the path is correct.")
    return False

# Example call to check Docker installation
if __name__ == "__main__":
    if check_docker_installed():
        logger.info("Docker is ready to use.")
    else:
        logger.error("Docker is not installed or not accessible.")
