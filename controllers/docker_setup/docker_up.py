import os
import subprocess
import sys
import time
import logging

# Set up logger
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

# Configure log file path to save in ~/Documents
log_file_path = os.path.join(os.path.expanduser('~'), 'Documents', 'athena_logs.log')
if not os.path.exists(os.path.dirname(log_file_path)):
    os.makedirs(os.path.dirname(log_file_path))

file_handler = logging.FileHandler(log_file_path, encoding='utf-8')
file_handler.setLevel(logging.DEBUG)
formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
file_handler.setFormatter(formatter)
logger.addHandler(file_handler)

console_handler = logging.StreamHandler()
console_handler.setLevel(logging.INFO)
console_handler.setFormatter(formatter)
logger.addHandler(console_handler)

# Update the PATH environment variable for GUI apps
env = os.environ.copy()
env['PATH'] += os.pathsep + '/usr/local/bin' + os.pathsep + '/usr/bin'

def check_docker_installed():
    try:
        logger.debug("Checking if Docker is installed...")
        subprocess.run(['docker', '--version'], check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env)
        logger.info("Docker is installed and accessible.")
        return True
    except subprocess.CalledProcessError:
        logger.error("Docker command failed during installation check.")
    except FileNotFoundError:
        logger.error("Docker executable not found. Ensure Docker is installed and the path is correct.")
    return False

def install_docker():
    if sys.platform.lower() == 'linux' or sys.platform.lower() == 'linux2':
        logger.info("Installing Docker on Linux...")
        # Path to your .sh file
        script_path = "controllers/docker_setup/docker_setup_linux.sh"
        # Run the script
        try:
            result = subprocess.run(["bash", script_path], check=True, text=True, capture_output=True)
            print("Script output:", result.stdout)
        except subprocess.CalledProcessError as e:
            print("Error:", e.stderr)
        logger.info("Docker installed and started on Linux.")
        return True
    
    elif sys.platform.lower() == 'darwin':  # macOS
        logger.info("Installing Docker Desktop using Homebrew...")
        if subprocess.run(['which', 'brew'], stdout=subprocess.PIPE, stderr=subprocess.PIPE).returncode != 0:
            logger.info("Homebrew not found. Installing Homebrew...")
            os.system('/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"')
        else:
            logger.info("Homebrew found.")
        os.system('brew install --cask docker')
        logger.info("Docker Desktop installed. Please start Docker Desktop manually to complete the installation.")
        return True
        
    elif sys.platform.lower() == 'win32':  # Windows
        logger.info("Please install Docker Desktop for Windows from https://www.docker.com/products/docker-desktop")
        return True
    
    logger.warning("Unsupported platform. Docker installation not performed.")
    return False

def pull_docker_image():
    try:
        logger.info("Pulling Docker image...")
        subprocess.run(['docker', 'pull', 'athenaclientapp/preprocess:latest'], check=True, env=env)
        logger.info("Docker image pulled successfully.")
        return True, "Docker image pulled successfully."
    except subprocess.CalledProcessError as e:
        logger.error(f"Error pulling Docker image: {e}")
        return False, f"Error pulling Docker image: {e}"

def run_docker_image():
    try:
        logger.info("Checking for existing Docker container named 'preprocess'...")
        existing_container = subprocess.run(['docker', 'ps', '-a', '--filter', 'name=preprocess', '--format', '{{.ID}}'], stdout=subprocess.PIPE, env=env)
        container_id = existing_container.stdout.decode().strip()

        if container_id:
            logger.info("Existing container found. Removing it...")
            subprocess.run(['docker', 'rm', '-f', container_id], check=True, env=env)

        logger.info("Running new Docker container...")
        subprocess.run(['docker', 'run', '-d', '-p', '52345:52345', '--name', 'preprocess', 'athenaclientapp/preprocess:latest'], check=True, env=env)
        logger.info("Docker container is running on port 52345.")
        return True, "Running Docker container on port 52345."

    except subprocess.CalledProcessError as e:
        logger.error(f"Error running Docker container: {e}")
        return False, f"Error running Docker container: {e}"

def check_container_status():
    logger.info("Checking container status...")
    time.sleep(10)  # Wait for the container to start
    result = subprocess.run(['docker', 'ps'], stdout=subprocess.PIPE, env=env)
    if b"52345->52345" in result.stdout:
        logger.info("Container is running successfully on port 52345.")
        return True, "Container is running successfully on port 52345!"
    else:
        logger.warning("Container not found running on port 52345. Fetching logs...")
        logs = subprocess.run(['docker', 'logs', 'preprocess'], stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env)
        logger.debug(f"Container logs: {logs.stdout.decode()}")
        return False, logs.stdout.decode()

if __name__ == '__main__':
    if not check_docker_installed():
        logger.info("Docker not found. Attempting installation...")
        install_docker()
    
    check_container_status()
