import customtkinter as ctk
from config import COLORS

class FinetuningFrame(ctk.CTkFrame):
    """A UI Frame for handling the finetuning process."""

    def __init__(self, master, switch_content, controller):
        super().__init__(master, fg_color="#1B1E23")  # Dark background color
        self.switch_content = switch_content
        self.controller = controller
        self.finetuning_completed = False

        # Layout Configuration
        self.configure_grid()
        self.create_title_label()
        self.create_content_frame()

    # --------------------- UI Layout Setup ---------------------

    def configure_grid(self):
        """Configure the grid layout for the frame."""
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)  # Makes row 1 expandable

    def create_title_label(self):
        """Create the title label."""
        title_label = ctk.CTkLabel(
            self, 
            text="Finetuning Section", 
            font=("Arial", 24, "bold"), 
            text_color="white"
        )
        title_label.grid(row=0, column=0, sticky="n", pady=(10, 15))

    def create_content_frame(self):
        """Create the main content frame."""
        content_frame = ctk.CTkFrame(self, fg_color="transparent")
        content_frame.grid(row=1, column=0, sticky="nsew")

        # Configure layout inside content frame
        content_frame.grid_columnconfigure(0, weight=1)
        content_frame.grid_rowconfigure(0, weight=1)

        inner_frame = self.create_inner_frame(content_frame)
        self.create_progress_section(inner_frame)
        self.create_button_section(inner_frame)

    def create_inner_frame(self, parent):
        """Create a frame to hold progress bar, labels, and buttons."""
        inner_frame = ctk.CTkFrame(parent, fg_color="transparent")
        inner_frame.grid(row=0, column=0)
        return inner_frame

    def create_progress_section(self, parent):
        """Create the progress bar and labels."""
        # Progress Bar
        self.progress_var = ctk.DoubleVar(value=0.0)
        self.progress_bar = ctk.CTkProgressBar(
            parent, 
            variable=self.progress_var, 
            width=400, 
            height=10, 
            progress_color="#3B8ED0"
        )
        self.progress_bar.pack(pady=(0, 10))

        # Percentage Label
        self.percentage_label = ctk.CTkLabel(
            parent, 
            text="0% Completed", 
            font=("Arial", 14), 
            text_color="white"
        )
        self.percentage_label.pack(pady=(0, 20))

        # Warning Label (Initially hidden)
        self.warning_label = ctk.CTkLabel(
            parent, 
            text="⚠️ Finetuning process failed. Please try again.", 
            font=("Arial", 14), 
            text_color="#FF0000"
        )
        self.warning_label.pack(pady=(0, 20))
        self.warning_label.pack_forget()

    def create_button_section(self, parent):
        """Create buttons for starting and continuing the finetuning process."""
        button_frame = ctk.CTkFrame(parent, fg_color="transparent")
        button_frame.pack(pady=(20, 0))

        # Start Finetuning Button
        self.btn_Start = ctk.CTkButton(
            button_frame, 
            text="Start Finetuning", 
            font=("Calibri", 18, "bold"), 
            command=lambda: self.start_finetuning(test_success=True),  # Modify for testing
            width=150, 
            height=50, 
            fg_color="#3A3F44", 
            hover_color="#565A60"
        )
        self.btn_Start.pack(side="left", padx=10)

        # Continue to Evaluation Button
        self.btn_Continue = ctk.CTkButton(
            button_frame, 
            text="Continue", 
            font=("Calibri", 18, "bold"), 
            command=self.continue_to_evaluation, 
            width=150, 
            height=50, 
            fg_color="#3A3F44", 
            hover_color="#565A60", 
            state="disabled"
        )
        self.btn_Continue.pack(side="left", padx=10)

    # --------------------- Finetuning Logic ---------------------

    def update_progress(self, value):
        """Update the progress bar and percentage label."""
        self.progress_var.set(value)
        self.percentage_label.configure(text=f"{int(value * 100)}% Completed")

    def start_finetuning(self, test_success=True):
        """Start the finetuning process."""

        # Disable buttons during the process
        self.btn_Start.configure(state="disabled")
        self.btn_Continue.configure(state="disabled")

        # Hide any previous warning
        self.warning_label.pack_forget()

        try:
            if test_success:
                # Simulate successful finetuning with incremental progress
                for i in range(11):
                    self.update_progress(i / 10)
                    self.master.after(100)  # Simulate delay
                    self.master.update()

                # Mark finetuning as completed
                self.finetuning_completed = True
                self.btn_Continue.configure(state="normal")
                self.btn_Start.configure(state="disabled")

                # Show success message
                self.warning_label.configure(
                    text="✔️ Finetuning completed successfully", 
                    text_color="#00FF00"
                )
                self.warning_label.pack()
            else:
                # Simulate failure by setting partial progress
                self.update_progress(0.3)
                raise Exception("Finetuning failed")

        except Exception:
            self.finetuning_failed()

    def finetuning_failed(self):
        """Handle finetuning failure."""
        # Show the warning message and reset progress
        self.warning_label.pack()
        self.update_progress(0.0)

        # Enable Start button, disable Continue button
        self.btn_Start.configure(state="normal")
        self.btn_Continue.configure(state="disabled")
        self.finetuning_completed = False

    def continue_to_evaluation(self):
        """Switch to the evaluation screen if finetuning is completed."""
        if self.finetuning_completed:
            self.switch_content("evaluation")
        else:
            self.warning_label.pack()  # Show warning if finetuning isn't complete

