import os
import time
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import WebDriverException, NoSuchWindowException
from utils.helpers import get_path

class ArgoWalletConnectionError(Exception):
    """Custom exception for wallet connection errors."""
    pass

class ArgoWallet_Connect:
    def __init__(self):
        load_dotenv()  # Load the existing .env file
        self.driver = self._setup_driver()

    def _setup_driver(self):
        """Set up the Selenium WebDriver."""
        options = Options()
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        options.add_argument('--disable-extensions')
        options.add_argument('--ignore-certificate-errors')  # Ignore SSL certificate errors
        options.add_argument('--disable-popup-blocking')     # Disable popup blocking
        options.add_argument('--disable-gpu')  # Disable GPU to prevent issues (useful for headless mode)

        try:
            return webdriver.Chrome(options=options)
        except WebDriverException as e:
            raise ArgoWalletConnectionError(f"Error setting up WebDriver: {e}")

    def _get_local_storage_item(self, key):
        """Retrieve an item from localStorage using Selenium."""
        try:
            return self.driver.execute_script(f"return window.localStorage.getItem('{key}');")
        except WebDriverException as e:
            raise ArgoWalletConnectionError(f"Error accessing localStorage for key '{key}': {e}")

    def _wait_for_storage_items(self, timeout=180, interval=1):
        """Wait for both accountInfo and User.userInfo to appear in localStorage."""
        end_time = time.time() + timeout
        while time.time() < end_time:
            try:
                # Check if the browser is still open, and exit the loop if it's closed
                if not self._is_browser_open():
                    raise ArgoWalletConnectionError("Browser was closed during connection attempt.")

                account_info = self._get_local_storage_item("accountInfo")
                user_info = self._get_local_storage_item("User")

                # Check if both items are present
                if account_info and user_info:
                    return account_info, user_info
                
            except Exception as e:
                raise ArgoWalletConnectionError(f"Error waiting for storage items: {e}")
            
            time.sleep(interval)  # Wait for a specified interval before checking again
        
        raise ArgoWalletConnectionError("Timeout reached: accountInfo or userInfo not found.")

    def _is_browser_open(self):
        """Check if the browser window is still open."""
        try:
            self.driver.current_window_handle  # This will throw an exception if the window is closed
            return True
        except (NoSuchWindowException, WebDriverException):
            return False

    def _read_env_file(self, filepath):
        """Read the current .env file and return it as a dictionary."""
        env_dict = {}
        try:
            if os.path.exists(filepath):
                with open(filepath, 'r') as f:
                    for line in f:
                        line = line.strip()
                        if line and not line.startswith("#"):
                            key_value = line.split("=", 1)
                            if len(key_value) == 2:
                                env_dict[key_value[0]] = key_value[1]
        except OSError as e:
            raise ArgoWalletConnectionError(f"Error reading .env file: {e}")
        return env_dict

    def _write_env_file(self, filepath, env_dict):
        """Write the updated values back to the .env file."""
        try:
            with open(filepath, 'w') as f:
                for key, value in env_dict.items():
                    f.write(f"{key}={value}\n")
        except OSError as e:
            raise ArgoWalletConnectionError(f"Error writing to .env file: {e}")

    def connect_and_update_account_info(self):
        """Main function to connect to the Argo Wallet and update the .env file."""
        try:
            # Open the website
            self.driver.get("https://test-argowallet.devolvedai.com/")
        except WebDriverException as e:
            self._safe_close()
            raise ArgoWalletConnectionError(f"Error accessing website: {e}")

        # Try to get both accountInfo and User.userInfo from localStorage
        try:
            account_info, user_info = self._wait_for_storage_items()
        except ArgoWalletConnectionError as e:
            self._safe_close()
            raise

        if account_info and user_info:
            
            # Load the current .env file content
            env_filepath = get_path('.env')
            env_vars = self._read_env_file(env_filepath)
            
            # Update the ACCOUNT_INFO with the new JSON string (already formatted as a string)
            env_vars["ACCOUNT_INFO"] = account_info

            # Write the updated .env file back
            self._write_env_file(env_filepath, env_vars)
            
        else:
            raise ArgoWalletConnectionError("Either accountInfo or User.userInfo not found.")

        # Close the browser after completing the task
        self._safe_close()

    def _safe_close(self):
        """Safely close the WebDriver instance."""
        try:
            if self.driver:
                self.driver.quit()
        except WebDriverException as e:
            print(f"Error closing the browser: {e}")

