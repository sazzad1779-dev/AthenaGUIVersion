import customtkinter as ctk
import threading
from PIL import Image
from config import Training_info
from controllers.history_contorller import post_history_data
from views.core.dialog import CustomDialog
from utils.helpers import get_asset_path
import webbrowser, os
from dotenv import load_dotenv

load_dotenv()
class EvaluationFrame(ctk.CTkFrame):
    def __init__(self, master, switch_content, controller):
        super().__init__(master)
        webbrowser.open(os.getenv('EVAL_MATRICS_URL'))  
        self.controller = controller
        self.switch_content = switch_content
        self.training_info = Training_info
        
        # Set minimum size for the frame
        self.configure(width=400, height=300)
        
        # Configure grid weights for responsiveness
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)
        
        # Initialize with minimum dimensions
        self.current_width = 400
        self.current_height = 300
        
        self.create_history()
        self.create_evaluation_content()
        


    # def create_evaluation_content(self):
    #     """Creates and displays evaluation content with image."""
    #     # Header
    #     header_label = ctk.CTkLabel(
    #         self, 
    #         text="Evaluation Section", 
    #         font=("Arial", 24, "bold")
    #     )
    #     header_label.grid(row=0, column=0, pady=10, sticky="ew")

    #     # Main evaluation frame
    #     self.evaluation_frame = ctk.CTkFrame(self)
    #     self.evaluation_frame.grid(row=1, column=0, padx=20, pady=20, sticky="nsew")
    #     self.evaluation_frame.grid_columnconfigure(0, weight=1)
    #     self.evaluation_frame.grid_rowconfigure(0, weight=1)

    #     # Content frame
    #     self.content_frame = ctk.CTkFrame(self.evaluation_frame, fg_color="transparent")
    #     self.content_frame.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")
    #     self.content_frame.grid_columnconfigure(0, weight=1)
    #     self.content_frame.grid_rowconfigure(0, weight=1)

    #     # Submit button frame (separate frame for better control)
    #     button_frame = ctk.CTkFrame(self.evaluation_frame, fg_color="transparent")
    #     button_frame.grid(row=1, column=0, pady=(0, 10), sticky="s")
        
    #     self.submit_button = ctk.CTkButton(
    #         button_frame,
    #         text="Continue",
    #         font=("Arial", 18, "bold"),
    #         command=self.show_finished_dialog,
    #         width=200,
    #         height=50
    #     )
    #     self.submit_button.pack(pady=(5, 0))



    def create_evaluation_content(self):
        """Creates and displays evaluation content with a user message and image."""
        # Header
        header_label = ctk.CTkLabel(
            self, 
            text="Evaluation Section", 
            font=("Arial", 24, "bold")
        )
        header_label.grid(row=0, column=0, pady=10, sticky="ew")

        # Main evaluation frame
        self.evaluation_frame = ctk.CTkFrame(self)
        self.evaluation_frame.grid(row=1, column=0, padx=20, pady=20, sticky="nsew")
        self.evaluation_frame.grid_columnconfigure(0, weight=1)
        self.evaluation_frame.grid_rowconfigure(0, weight=1)

        # Content frame
        self.content_frame = ctk.CTkFrame(self.evaluation_frame, fg_color="transparent")
        self.content_frame.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")
        self.content_frame.grid_columnconfigure(0, weight=1)
        self.content_frame.grid_rowconfigure(0, weight=1)

        # Message for the user
        message_label = ctk.CTkLabel(
            self.content_frame,
            text=(
                "The evaluation details are now available in your browser.\n"
                "Please check the evaluation page for more information:"
            ),
            font=("Arial", 16, "italic"),
            justify="center",  
            wraplength=350,    
            text_color="white"  
        )
        message_label.grid(row=0, column=0, pady=10, padx=10)

        # Clickable URL
        url_label = ctk.CTkLabel(
            self.content_frame,
            text="http://localhost:52345/api/eval/matrics/",
            font=("Arial", 16, "underline"),
            justify="center",  
            text_color="white", 
            cursor="hand2"  
        )
        url_label.grid(row=1, column=0, pady=5)
        url_label.bind("<Button-1>", lambda e: self.open_url("http://localhost:52345/api/eval/matrics/"))

        # Submit button frame (separate frame for better control)
        button_frame = ctk.CTkFrame(self.evaluation_frame, fg_color="transparent")
        button_frame.grid(row=2, column=0, pady=(0, 10), sticky="s")
        
        self.submit_button = ctk.CTkButton(
            button_frame,
            text="Continue",
            font=("Arial", 18, "bold"),
            command=self.show_finetune_dialog,
            width=200,
            height=50,
            cursor="hand2"
        )
        self.submit_button.pack(pady=(5, 0))

    def open_url(self, url):
        """Open the given URL in the default web browser."""
        webbrowser.open(url)


    def calculate_image_size(self):
        """Calculate responsive image size based on window size."""
        # Get current frame size with minimum bounds
        frame_width = max(self.winfo_width(), 400)  # Minimum width
        frame_height = max(self.winfo_height(), 300)  # Minimum height
        
        # Base image size and aspect ratio
        base_width = 1050
        base_height = 350
        aspect_ratio = base_width / base_height
        
        # Calculate new size maintaining aspect ratio
        # Use 90% of frame width as maximum width
        max_width = int(frame_width * 0.9)
        max_height = int(frame_height * 0.8)  # Leave room for other elements
        
        # Calculate dimensions maintaining aspect ratio
        if max_width / aspect_ratio <= max_height:
            # Width is the limiting factor
            new_width = max_width
            new_height = int(new_width / aspect_ratio)
        else:
            # Height is the limiting factor
            new_height = max_height
            new_width = int(new_height * aspect_ratio)
            
        # Ensure minimum dimensions
        new_width = max(new_width, 300)  # Minimum width
        new_height = max(new_height, 100)  # Minimum height
        
        return (new_width, new_height)

    
    def create_history(self):
        hist_data = {
            'competition_id': self.controller.competition_id,
            'competition_start_date': '2024-01-01',
            'competition_end_date': '2024-01-10',
            'competition_type': 'type_a',
            'experiment_date': '2024-01-05',
            'accuracy_score': 0.93,
            'benchmark': 'benchmark_a'
        }
        post_history_data(hist_data)

    def show_finetune_dialog(self):
        dialog_width = 400
        dialog_height = 200
        self.submit_button.configure(state="disabled")

        dialog = CustomDialog(self, message='Would you like to try again for finetune?')
        dialog.geometry(f"{dialog_width}x{dialog_height}")
        dialog.resizable(False, False)
        dialog.update_idletasks()

        x = self.winfo_rootx() + (self.winfo_width() // 2) - (dialog_width // 2)
        y = self.winfo_rooty() + (self.winfo_height() // 2) - (dialog_height // 2)
        dialog.geometry(f"+{x}+{y}")

        dialog.lift()
        dialog.grab_set()
        self.wait_window(dialog)

        if dialog.user_response == 'No':
            self.show_finished_dialog()
        elif dialog.user_response == 'Yes':
            self.switch_content("load_dataset")
        else:
            self.submit_button.configure(state="normal")

    def show_finished_dialog(self):
        dialog_width = 400
        dialog_height = 200

        dialog = CustomDialog(self, message='Do you want to finish the competition?')
        dialog.geometry(f"{dialog_width}x{dialog_height}")
        dialog.resizable(False, False)
        dialog.update_idletasks()

        x = self.winfo_rootx() + (self.winfo_width() // 2) - (dialog_width // 2)
        y = self.winfo_rooty() + (self.winfo_height() // 2) - (dialog_height // 2)
        dialog.geometry(f"+{x}+{y}")

        dialog.lift()
        dialog.grab_set()
        self.wait_window(dialog)

        if dialog.user_response == 'Yes':
            self.switch_content("submit")
        elif dialog.user_response == 'No':
            self.switch_content("competition")
        else:
            self.submit_button.configure(state="normal")