import customtkinter as ctk
import threading
from dotenv import dotenv_values
import json
from controllers.upload_data_controller import upload, fetch_progress_data_upload
from utils.helpers import get_path
class SubmitFrame(ctk.CTkFrame):
    def __init__(self, master, switch_content, controller):
        super().__init__(master)
        self.controller = controller
        self.switch_content = switch_content

        # Grid Configuration
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)  # Make middle row expandable

        # Title at the top
        self.processing_label = ctk.CTkLabel(
            self, 
            text="Submit Section", 
            font=("Arial", 20, "bold")
        )
        self.processing_label.grid(row=0, column=0, pady=20)

        # Center content frame
        center_frame = ctk.CTkFrame(self, fg_color="transparent")
        center_frame.grid(row=1, column=0, sticky="nsew")
        center_frame.grid_columnconfigure(0, weight=1)
        center_frame.grid_rowconfigure(0, weight=1)

        # Progress elements container
        progress_container = ctk.CTkFrame(center_frame, fg_color="transparent")
        progress_container.grid(row=0, column=0)

        # Progress bar
        self.progress_var = ctk.DoubleVar(value=0)
        self.progress_bar = ctk.CTkProgressBar(
            progress_container,
            width=400,
            height=10,
            progress_color="#3B8ED0"
        )
        self.progress_bar.set(self.progress_var.get())
        self.progress_bar.pack(pady=(0, 10))

        # Progress/Error label
        self.progress_label = ctk.CTkLabel(
            progress_container,
            text="0% Completed",
            font=("Arial", 14, "bold")
        )
        self.progress_label.pack(pady=(0, 20))

        # Continue button
        self.btn_Continue = ctk.CTkButton(
            progress_container,
            text="Dashboard",
            command=self.continue_to_dashboard,
            font=("Calibri", 18, "bold"),
            width=200,
            height=50,
            fg_color="#3A3F44",
            hover_color="#565A60"
        )
        self.btn_Continue.pack(pady=(10, 0))
        self.btn_Continue.pack_forget()  # Initially hidden

        # Event to stop the progress thread
        self.stop_progress_event = threading.Event()
        
        # Start processing
        self.start_processing()

    def start_processing(self):
        # Start both threads, and they will stop if `stop_progress_event` is set
        threading.Thread(target=self.post_file, daemon=True).start()        
        threading.Thread(target=self.fetch_progress, daemon=True).start()

    def post_file_ipfs(self):
        
        try:
            env_vars = dotenv_values(get_path(".env"))
            api_key = env_vars.get('API_KEY')
            acc = env_vars.get('ACCOUNT_INFO')
            
            if acc != 'None':
                acc_info = json.loads(acc)['accountInfo'][0]
                # Prepare data dictionary
                data = {
                    'api_key': api_key,
                    'competition_id': self.controller.competition_id,
                    'walletAddress': acc_info['address'],
                    'mnemonic': acc_info['mnemonic'],
                    'iv': acc_info['iv'],
                    'tag': acc_info['tag'],
                }

                # Upload data
                upload(data)
            else:
                print("ACCOUNT_INFO not found or None value in .env file")

        except Exception as e:
            self.stop_progress_event.set() 
            self.update_gui(error=f"Upload failed: {str(e)}")

    def fetch_progress(self):
        try:
            while not self.stop_progress_event.is_set():
                for progress in fetch_progress_data_upload():
                    if self.stop_progress_event.is_set():
                        return  # Stop fetching if the event is set

                    if progress is None:
                        self.update_gui(error="Error: expected a valid progress value, got NoneType.")
                        return

                    if progress >= 0.99:
                        self.update_gui(progress=1.0, completed=True)
                        return
                    else:
                        self.update_gui(progress=progress)

        except Exception as e:
            self.update_gui(error=f"Error: {str(e)}")
            self.stop_progress_event.set()  # Stop further progress updates if an error occurs

    def update_gui(self, progress=0, completed=False, error=None):
        if error:
            self.progress_label.configure(
                text=error,
                text_color="#FF0000"  # Bright red for error
            )
        else:
            self.progress_var.set(progress)
            self.progress_bar.set(self.progress_var.get())
            self.progress_label.configure(text=f"{int(progress * 100)}% Completed")

            if completed:
                self.progress_label.configure(text="Preprocessing Completed!", text_color="green")
                self.btn_Continue.pack()  # Show continue button when complete

    def continue_to_dashboard(self):
        self.pack_forget()
        self.switch_content("dashboard")
