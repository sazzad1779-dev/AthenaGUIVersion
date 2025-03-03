
import customtkinter as ctk
import threading
from config import Training_info
from controllers.history_contorller import post_history_data
from views.core.dialog import CustomDialog

class EvaluationFrame(ctk.CTkFrame):
    def __init__(self, master, switch_content, controller):
        super().__init__(master)
        self.controller = controller
        self.switch_content = switch_content
        self.training_info = Training_info
        self.create_history()
        self.create_evaluation_content()

    def create_evaluation_content(self):
        """Creates and displays evaluation content."""
        ctk.CTkLabel(self, text="Evaluation Section", font=("Arial", 24, "bold")).pack(pady=10)

        evaluation_frame = ctk.CTkFrame(self, width=700, height=400)
        evaluation_frame.pack(fill="both", padx=20, pady=20)

        content_frame = ctk.CTkFrame(evaluation_frame, fg_color="transparent")
        content_frame.pack(fill="both", expand=True, padx=20, pady=20)

        benchmark_frame = self.create_benchmark_table(content_frame)
        benchmark_frame.pack(side="left", fill="both", expand=True, padx=10, pady=10)

        training_frame = self.create_training_info_table(content_frame)
        training_frame.pack(side="right", fill="both", expand=True, padx=10, pady=10)

        self.submit_button = ctk.CTkButton(
            evaluation_frame,
            text="Continue",
            font=("Arial", 18, "bold"),
            command=self.show_finetune_dialog,
            width=200,
            height=50
        )
        self.submit_button.pack(pady=(20, 10))

    def create_benchmark_table(self, parent_frame):
        """Creates and displays the benchmark table."""
        benchmark_frame = ctk.CTkFrame(parent_frame, fg_color="transparent")
        
        benchmark_label = ctk.CTkLabel(
            benchmark_frame, 
            text="Model Benchmark:", 
            font=("Arial", 16, "bold")
        )
        benchmark_label.pack(pady=(10, 10), anchor="nw", padx=20)

        table_frame = ctk.CTkScrollableFrame(benchmark_frame, height=200)
        table_frame.pack(pady=5, padx=20, fill="x", expand=True)

        headers = ["Dataset", "Shots", "Metric", "Score"]
        for j, header in enumerate(headers):
            ctk.CTkLabel(
                table_frame,
                text=header,
                font=("Arial", 14, "bold")
            ).grid(row=0, column=j, padx=10, pady=5)

        benchmark_data = [
            ("ARC Challenge", "N/A", "Accuracy", "45.2"),
            ("MMLU", "5-Shot", "Accuracy", "68.5"),
            ("GSM8K", "8 Shot", "Accuracy", "65.2"),
            ("HumanEval", "N/A", "Pass Rate", "52.3")
        ]

        for i, row in enumerate(benchmark_data, start=1):
            for j, value in enumerate(row):
                ctk.CTkLabel(
                    table_frame,
                    text=str(value),
                    font=("Arial", 14)
                ).grid(row=i, column=j, padx=10, pady=5)

        return benchmark_frame

    def create_training_info_table(self, parent_frame):
        """Creates and displays the training information table."""
        training_frame = ctk.CTkFrame(parent_frame, fg_color="transparent")
        
        training_label = ctk.CTkLabel(
            training_frame,
            text="Training Information:",
            font=("Arial", 16, "bold")
        )
        training_label.pack(pady=(10, 10), anchor="nw", padx=20)

        scrollable_frame = ctk.CTkScrollableFrame(training_frame, height=200)
        scrollable_frame.pack(pady=5, fill="x", expand=True, padx=10)

        row_num = 0
        for key, value in self.training_info["training_metrics"]["evaluation_metrics"].items():
            key_label = ctk.CTkLabel(
                scrollable_frame, 
                text=f"{key}:", 
                font=("Arial", 14)
            )
            value_label = ctk.CTkLabel(
                scrollable_frame, 
                text=f"{value}", 
                font=("Arial", 14)
            )
            key_label.grid(row=row_num, column=0, sticky="w", padx=10, pady=2)
            value_label.grid(row=row_num, column=1, sticky="w", padx=10, pady=2)
            row_num += 1

        return training_frame

    def create_history(self):

        hist_data =  {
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
        # Set fixed dimensions for the dialog
        dialog_width = 400
        dialog_height = 200

        # Disable the Continue button while the dialog is open
        self.submit_button.configure(state="disabled")

        # Create the first dialog with fixed width and height
        dialog = CustomDialog(self, message='Would you like to try again for finetune?')
        dialog.geometry(f"{dialog_width}x{dialog_height}")
        dialog.resizable(False, False)  # Make the dialog non-resizable
        dialog.update_idletasks()  # Ensure dialog is fully rendered before moving

        # Center the dialog
        x = self.winfo_rootx() + (self.winfo_width() // 2) - (dialog_width // 2)
        y = self.winfo_rooty() + (self.winfo_height() // 2) - (dialog_height // 2)
        dialog.geometry(f"+{x}+{y}")

        # Keep the dialog on top and prevent interaction with the main window
        dialog.lift()  # Bring the dialog to the front
        dialog.grab_set()  # Prevent interaction with the main window

        self.wait_window(dialog)  # Wait until the dialog is closed

        # Handle dialog response
        if dialog.user_response == 'No':
            self.show_finished_dialog()
        elif dialog.user_response == 'Yes':
            self.switch_content("load_dataset")
        else:
            self.submit_button.configure(state="normal")

    def show_finished_dialog(self):
        # Set fixed dimensions for the dialog
        dialog_width = 400
        dialog_height = 200

        # Create the second dialog with fixed width and height
        dialog = CustomDialog(self, message='Do you want to finish the competition?')
        dialog.geometry(f"{dialog_width}x{dialog_height}")
        dialog.resizable(False, False)  # Make the dialog non-resizable
        dialog.update_idletasks()  # Ensure dialog is fully rendered before moving

        # Center the dialog
        x = self.winfo_rootx() + (self.winfo_width() // 2) - (dialog_width // 2)
        y = self.winfo_rooty() + (self.winfo_height() // 2) - (dialog_height // 2)
        dialog.geometry(f"+{x}+{y}")

        # Keep the dialog on top and prevent interaction with the main window
        dialog.lift()  # Bring the dialog to the front
        dialog.grab_set()  # Prevent interaction with the main window

        self.wait_window(dialog)  # Wait until the dialog is closed

        # Handle dialog response
        if dialog.user_response == 'Yes':
            self.switch_content("submit")
        elif dialog.user_response == 'No':
            self.switch_content("competition")
        else:
            # Re-enable the Continue button after the second dialog is closed
            self.submit_button.configure(state="normal")
