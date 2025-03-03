import customtkinter as ctk
import sys
import threading  # Import threading for background operations
from controllers.docker_setup.docker_up import *  # Assuming this imports Docker-related functions
from controllers.log_controller import post
import logging
import os

# Function to get the path for the log file in the ~/Documents directory
def get_log_file_path(filename):
    """Get the path to the log file in the ~/Documents directory."""
    documents_path = os.path.join(os.path.expanduser('~'), 'Documents')
    if not os.path.exists(documents_path):
        os.makedirs(documents_path)  # Create the directory if it doesn't exist
    return os.path.join(documents_path, filename)

# Path for the log file
log_file_path = get_log_file_path('athena_logs.log')

# Set up logger
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

# Create a file handler for the logger with the path to ~/Documents
file_handler = logging.FileHandler(log_file_path, encoding='utf-8')
file_handler.setLevel(logging.DEBUG)

# Create a console handler
console_handler = logging.StreamHandler(sys.__stdout__)  # Use the original stdout for the console handler
console_handler.setLevel(logging.INFO)

# Set format for the handlers
formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
file_handler.setFormatter(formatter)
console_handler.setFormatter(formatter)

# Add handlers to the logger
if not logger.hasHandlers():
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

# Redirect print to logger
# class LoggerWriter:
#     def __init__(self, level):
#         self.level = level
#         self.buffer = ''

#     def write(self, message):
#         if message.strip():  # Ignore empty newlines
#             self.level(message.rstrip())

#     def flush(self):
#         pass

#     def fileno(self):
#         """Return the file descriptor of the original stdout to prevent recursion."""
#         return sys.__stdout__.fileno()  # Use original sys.stdout to avoid recursion

# # Redirect sys.stdout and sys.stderr to logger
# sys.stdout = LoggerWriter(logger.info)
# sys.stderr = LoggerWriter(logger.error)
logger.debug(log_file_path)
class DockerCheckingFrame(ctk.CTkFrame):
    def __init__(self, master, switch_content=None, controller=None):
        logger.debug("Initializing DockerCheckingFrame...")
        super().__init__(master)
        self.controller = controller
        self.switch_content = switch_content

        try:
            # Configure the layout
            logger.debug("Configuring layout...")
            self.configure_layout()

            # Initialize buttons and labels
            logger.debug("Initializing buttons and labels...")
            self.initialize_buttons_and_labels()

            # Start Docker checking in a separate thread
            logger.debug("Starting Docker check thread...")
            self.start_docker_check_thread()
        except Exception as e:
            logger.error("Error during initialization of DockerCheckingFrame: %s", e)

    def configure_layout(self):
        """Configures the main layout of the frame."""
        logger.debug("Configuring layout of the frame...")
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)
        self.main_container = ctk.CTkFrame(self)
        self.main_container.grid(row=0, column=0, sticky="nsew", padx=20, pady=20, rowspan=2)
        self.main_container.grid_columnconfigure(0, weight=1)
        self.main_container.grid_rowconfigure(1, weight=1)
        logger.debug("Layout configured successfully.")

    def initialize_buttons_and_labels(self):
        """Initializes buttons, labels, and other UI elements."""
        logger.debug("Initializing UI elements...")
        try:
            # Title Labels
            global_title = ctk.CTkLabel(self.main_container, text="System Configurations", font=("Arial", 24, "bold"))
            global_title.grid(row=0, column=0, pady=(10, 10), padx=20, sticky="n")
            logger.debug("Global title label added.")

            docker_title = ctk.CTkLabel(self.main_container, text="Docker Configuration Checking", font=("Arial", 16, "bold"))
            docker_title.grid(row=1, column=0, pady=(3, 5), padx=20, sticky="nsew")
            logger.debug("Docker title label added.")

            # Scrollable Frame
            self.scrollable_frame = ctk.CTkScrollableFrame(self.main_container)
            self.scrollable_frame.grid(row=2, column=0, sticky="nsew", padx=20, pady=20)
            logger.debug("Scrollable frame added.")

            # Button Container
            self.button_container = ctk.CTkFrame(self.main_container, fg_color="transparent")
            self.button_container.grid(row=3, column=0, sticky="ew", padx=20, pady=10)
            self.button_container.grid_columnconfigure((0, 3), weight=1)  # Left and right space
            self.button_container.grid_columnconfigure((1, 2), weight=0)  # Buttons
            logger.debug("Button container added.")

            # Warning Label
            self.warning_label = ctk.CTkLabel(self.button_container, text="Waiting for docker checking.", font=("Arial", 14))
            self.warning_label.grid(row=0, column=0, columnspan=4, pady=(0, 10))
            logger.debug("Warning label initialized.")

            # Back and Continue Buttons
            self.btn_Back = ctk.CTkButton(self.button_container, text="Back", font=("Calibri", 18, "bold"),
                                          command=self.back_action, width=150, height=50)
            self.btn_Back.grid(row=1, column=1, padx=10)
            logger.debug("Back button initialized.")

            self.btn_Continue = ctk.CTkButton(self.button_container, text="Continue", font=("Calibri", 18, "bold"),
                                              command=self.start_preprocessing, width=150, height=50, state="disabled")
            self.btn_Continue.grid(row=1, column=2, padx=10)
            logger.debug("Continue button initialized.")
        except Exception as e:
            logger.error("Error during UI element initialization: %s", e)

    def start_docker_check_thread(self):
        """Starts Docker checking in a separate thread to keep the GUI responsive."""
        try:
            logger.debug("Starting Docker checking thread...")
            self.docker_thread = threading.Thread(target=self.perform_docker_check)
            self.docker_thread.start()
            logger.debug("Docker checking thread started.")
        except Exception as e:
            logger.error("Error starting Docker checking thread: %s", e)

    def post_log_data(self):
        try:
            logger.debug("Posting log data to server...")
            post(self.data)
            logger.debug("Log data posted successfully.")
        except Exception as e:
            logger.error("Error while posting log data: %s", e)

    def start_preprocessing_(self, message):
        logger.debug("Starting preprocessing with message: %s", message)
        try:
            self.data = {
            "competitionId": self.controller.competition_id,
            "systemType":"windows",
            "activityType": "dockerConfiguration",
            "activityData": message,
            }
            fetch_thread = threading.Thread(target=self.post_log_data)
            fetch_thread.start()
            logger.debug("Preprocessing thread started.")
        except Exception as e:
            logger.error("Error during preprocessing: %s", e)

    def perform_docker_check(self):
        """Checks Docker setup in a separate thread and updates the UI based on the results."""
        try:
            logger.debug("Performing Docker check...")
            if self.docker_checking():
                self.update_status("✅ Docker setup successfully", "green")
                self.btn_Continue.configure(state="normal")
                self.start_preprocessing_('Docker setup successfully')
                logger.info("Docker setup completed successfully.")
            else:
                self.update_status("⚠️ Docker setup failed.", "red")
                self.btn_Continue.configure(state="disabled")
                self.start_preprocessing_('Docker setup failed')
                logger.warning("Docker setup failed.")
        except Exception as e:
            logger.error("Error during Docker check: %s", e)

    def docker_checking(self):
        """Performs Docker-related checks."""
        logger.debug("Starting Docker checking logic...")
        try:
            row = 0
            logger.debug("Checking if Docker is installed...")
            if check_docker_installed():
                logger.info("Docker is installed.")
                row = self.add_dynamic_labels("Docker is installed.", row)
            else:
                logger.warning("Docker is not installed.")
                row = self.add_dynamic_labels("Docker is not installed.", row)
                if sys.platform.lower() == 'win32':
                    logger.warning("Docker needs to be installed manually on Windows.")
                    row = self.add_dynamic_labels("Please Install Docker Manually.", row)
                else:
                    logger.debug("Attempting to install Docker...")
                    row = self.add_dynamic_labels("Installing Docker...", row)
                    if not install_docker():
                        logger.error("Docker installation failed.")
                        return False

            # Check if Docker container is running
            logger.debug("Checking if the Docker container is running on port 52345...")
            self.add_dynamic_labels("Checking if the container is running on port 52345...", row)
            status, message = check_container_status()
            if status:
                logger.info("Container status: %s", message)
                row = self.add_dynamic_labels(message, row)
                return True
            else:
                logger.warning("Container not running, attempting to pull image...")
                row = self.add_dynamic_labels("Pulling Docker image...", row)
                row = self.add_dynamic_labels("It will take a few minutes to complete. Please wait...", row)
                status, message = pull_docker_image()
                if status:
                    logger.info("Docker image pulled successfully: %s", message)
                    row = self.add_dynamic_labels(message, row)
                    status, message = run_docker_image()
                    if status:
                        logger.info("Docker image running successfully: %s", message)
                        row = self.add_dynamic_labels(message, row)
                        return True
                    else:
                        logger.error("Failed to run Docker image: %s", message)
                        row = self.add_dynamic_labels(message, row)
                        return False
                else:
                    logger.error("Failed to pull Docker image: %s", message)
                    row = self.add_dynamic_labels(message, row)
                    return False
        except Exception as e:
            logger.error("Error during Docker checking logic: %s", e)
            return False

    def add_dynamic_labels(self, text, row):
        """Dynamically adds labels to the scrollable frame."""
        logger.debug("Adding dynamic label: %s", text)
        try:
            label = ctk.CTkLabel(self.scrollable_frame, text=text, font=("Arial", 14))
            label.grid(row=row, column=0, padx=10, pady=2, sticky="w")
            return row + 1
        except Exception as e:
            logger.error("Error adding dynamic label: %s", e)
            return row

    def update_status(self, message, color):
        """Updates the status message in the warning label."""
        logger.debug("Updating status: %s", message)
        try:
            self.warning_label.configure(text=message, text_color=color)
            self.warning_label.grid()
            logger.debug("Status updated to: %s", message)
        except Exception as e:
            logger.error("Error updating status: %s", e)

    def back_action(self):
        """Handles the 'Back' button action."""
        logger.debug("Back button clicked, navigating to system_check.")
        try:
            self.switch_content("system_check")
        except Exception as e:
            logger.error("Error during back action: %s", e)

    def start_preprocessing(self):
        """Handles the 'Continue' button action."""
        logger.debug("Continue button clicked, starting preprocessing.")
        try:
            self.switch_content("load_dataset")
        except Exception as e:
            logger.error("Error during start_preprocessing action: %s", e)
