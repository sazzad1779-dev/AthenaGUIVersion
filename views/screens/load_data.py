import customtkinter as ctk
from utils.helpers import load_icon_ld
from config import ICONS
from customtkinter import filedialog
from pathlib import Path
from utils.toast import Toast

class LoadDataFrame(ctk.CTkFrame):
    """Preprocessing content that goes into main_area."""

    def __init__(self, master, switch_content, controller):
        super().__init__(master)
        self.master = master
        self.switch_content = switch_content
        self.controller = controller
        self.directory_path = None

        # Title Label at the top
        ctk.CTkLabel(self, text="Load Your Dataset", font=("Arial", 20, "bold")).pack(pady=20, anchor="n")

        # Buttons Frame for file selection
        button_frame = ctk.CTkFrame(self)
        button_frame.pack(pady=10, padx=20, fill="none", expand=False)

        # Load icon using load_icon_ld for light/dark theme consistency
        self.image_icon_image = load_icon_ld(
            icon_name="upload",  # Assuming 'upload' key is present in your ICONS dictionary
            Image_size=180,
            ctkImage_size=120
        )

        # Button to select the file
        self.button_to_select = ctk.CTkButton(
            button_frame,
            text="",
            width=42,
            image=self.image_icon_image,
            command=self.selectfile,
            anchor="center",
            fg_color='transparent'
        )
        self.button_to_select.pack(padx=10, pady=0)

        ctk.CTkLabel(self, text="Please select dataset directory", font=("Arial", 15),text_color=["#494949","#c2c2c2"],fg_color=["#fcfcfe","#39404d"]).pack(pady=20, anchor="n")


        # Response Label for selected file
        response_frame = ctk.CTkFrame(self, fg_color="transparent")
        response_frame.pack(pady=10, padx=20, fill="none", expand=False)
        self.response_label = ctk.CTkLabel(
            response_frame, text="Please select the dataset first.", font=("Arial", 12), text_color=['black', "white", ],
        )
        self.response_label.pack()

        # Continue Button positioned closer to the bottom without too much gap
        button_container = ctk.CTkFrame(self,
            fg_color='transparent')
        button_container.pack( pady=20, padx=10, anchor="s")
        self.btn_Continue = ctk.CTkButton(
            button_container,
            text="Continue",
            font=("Calibri", 18, "bold"),
            command=self.start_preprocessing,
            width=150,
            height=50,
            # fg_color='transparent'
        )
        self.btn_Continue.pack(padx=10, pady=10)

    def selectfile(self):
        filename = filedialog.askdirectory()
        if len(filename) > 0:
            self.directory_path = filename
            self.response_label.configure(text=filename, text_color="Green")
            
        else:
            self.response_label.configure(text="Directory not selected! Please select dataset directory", text_color="red")
            
    
    def start_preprocessing(self):
        """Placeholder method for starting preprocessing."""
        
        if self.directory_path:
            file = Path(self.directory_path)
            if file.exists():
                self.controller.set_file_path(self.directory_path)
                self.pack_forget()
                self.switch_content("preprocessing")
            else:
                print("File not found!")
