import customtkinter as ctk
import threading
import os
from dotenv import dotenv_values
from controllers.preprocessing.data_controller import DataController  
from controllers.preprocessing.progress_controller import ProgressController
from controllers.log_controller import post
from utils.helpers import get_path
class PreprocessingProgressFrame(ctk.CTkFrame):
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
            text="Processing with Progress Section", 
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

        # Button Frame to hold Back and Continue buttons
        button_frame = ctk.CTkFrame(progress_container, fg_color="transparent")
        button_frame.pack(pady=(10, 0))

        # Back button (initially disabled)
        self.btn_Back = ctk.CTkButton(
            button_frame,
            text="Back",
            command=self.go_back,  # Method to handle the back action
            font=("Calibri", 18, "bold"),
            width=200,
            height=50,
            fg_color="#3A3F44",
            hover_color="#565A60",
            state="disabled"  # Initially disabled
        )
        self.btn_Back.grid(row=0, column=0, padx=(0, 10))  # Positioned on the left

        # # Continue button (initially hidden)
        # self.btn_Continue = ctk.CTkButton(
        #     button_frame,
        #     text="Continue",
        #     command=self.continue_to_finetuning,
        #     font=("Calibri", 18, "bold"),
        #     width=200,
        #     height=50,
        #     fg_color="#3A3F44",
        #     hover_color="#565A60",
        #     state="disabled"  # Initially disabled
        # )


        self.btn_Continue = ctk.CTkButton(
            button_frame,
            text="Continue",
            command=self.continue_to_evaluation_view,  # Calls the updated method
            font=("Calibri", 18, "bold"),
            width=200,
            height=50,
            fg_color="#3A3F44",
            hover_color="#565A60",
            state="disabled"  # Initially disabled
        )


        # self.btn_Continue = ctk.CTkButton(
        #     button_frame,
        #     text="Continue",
        #     command=self.continue_to_evaluation,
        #     font=("Calibri", 18, "bold"),
        #     width=200,
        #     height=50,
        #     fg_color="#3A3F44",
        #     hover_color="#565A60",
        #     state="disabled"  # Initially disabled
        # )
        self.btn_Continue.grid(row=0, column=1)  # Positioned on the right

        # Event to stop the progress thread
        self.stop_progress_event = threading.Event()
        self.file_path = self.controller.get_file_path()
        
        # Start processing
        self.start_processing()

    def start_processing(self):
        env_vars = dotenv_values(get_path(".env"))
        api_key = env_vars.get('API_KEY')

        self.data_controller = DataController(api_key)
        self.progress_controller = ProgressController()
        
        threading.Thread(target=self.fetch_progress, daemon=True).start()
        threading.Thread(target=self.post_file, daemon=True).start()

    def post_file(self):
        try:
            self.file_url = self.data_controller.post_data(self.file_path)
        except Exception as e:
            self.stop_progress_event.set()
            self.schedule_gui_update(error=f"{str(e)}")

    def fetch_progress(self):
        try:
            while not self.stop_progress_event.is_set():
                for progress in self.progress_controller.fetch_progress(self.file_path):
                    if self.stop_progress_event.is_set():
                        return

                    if progress is None:
                        self.schedule_gui_update(error="Error: expected str, bytes or os.PathLike object, not NoneType")
                        return

                    if progress >= 0.99:
                        progress = 1.0
                        self.schedule_gui_update(progress=progress, completed=True)
                        return
                    else:
                        self.schedule_gui_update(progress=progress)

                if self.stop_progress_event.is_set():
                    return

        except Exception as e:
            self.schedule_gui_update(error=f"Error: {str(e)}")

    def schedule_gui_update(self, progress=0, completed=False, error=None):
        """This method schedules the GUI update in the main thread."""
        self.after(0, self.update_gui, progress, completed, error)

    def update_gui(self, progress=0, completed=False, error=None):
        """This method performs the actual GUI update."""
        if error:
            self.progress_label.configure(
                text=error,
                text_color="#FF0000"  # Bright red for error
            )
            self.start_preprocessing_('Error, ' + error)
            if self.winfo_exists():  # Ensure widget still exists
                # Enable the Back button if there's an error
                self.progress_label.configure(
                    text=error,
                    text_color="#FF0000"  # Bright red for error
                )
                self.btn_Back.configure(state="normal")  # Enable Back button
        else:
            if self.winfo_exists():  # Ensure widget still exists
                self.progress_var.set(progress)
                self.progress_bar.set(self.progress_var.get())
                self.progress_label.configure(text=f"{int(progress * 100)}% Completed")

            if completed:
                
                self.progress_label.configure(text="Preprocessing Completed!", text_color="green")
                self.btn_Continue.configure(state="normal")  # Enable Continue button
                self.start_preprocessing_('Preprocessing Completed!')
    def continue_to_finetuning(self):
        self.pack_forget()
        # self.switch_content("finetuning")

    def continue_to_evaluation_view(self):
        """
        This method handles the action when the Continue button is clicked.
        """
        # Open the URL in the default web browser
        import webbrowser
        webbrowser.open("http://localhost:52345/api/eval/matrics/")
        
        # Optionally, switch to a new content or perform any additional action
        self.switch_content("evaluation")


    def post_log_data(self,):
        
        # post(self.data)
        return

    def start_preprocessing_(self, message):

        self.data = {
        "competitionId": self.controller.competition_id,
        "systemType":"windows",
        "activityType": "preprocess",
        "activityData": message,
         }
        
        fetch_thread = threading.Thread(target=self.post_log_data)
        fetch_thread.start()
    def go_back(self):
        """Handle the action when Back button is clicked."""
        self.pack_forget()
        self.switch_content("preprocessing")  # Replace with the actual previous screen key
