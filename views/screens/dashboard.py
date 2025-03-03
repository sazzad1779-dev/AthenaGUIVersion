import customtkinter as ctk
from utils.helpers import load_icon_ld, get_asset_path
from config import COLORS#, ICONS
# from PIL import Image
# from matplotlib.figure import Figure
# from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
# import json
import threading
from dotenv import load_dotenv, dotenv_values
from controllers.dashboard_controller import get_data
from utils.helpers import get_path


class DashboardFrame(ctk.CTkFrame):
    """Dashboard content that displays sections with various metrics."""

    def __init__(self, master, switch_content, controller):
        super().__init__(master)
        self.controller = controller
        self.data = None  

        env_vars = dotenv_values(get_path(".env"))
        user_name = env_vars.get('USER_NAME')

        ctk.CTkLabel(self, text=f"Welcome, {user_name}!", font=("Arial", 24)).pack(pady=20)
                
        # if  self.controller.get_user_wallet() == None:
        #     ctk.CTkLabel(self, text=f"Please connect your wallet.", font=("Arial", 14),text_color="red").pack(pady=20)

        self.sections_frame = ctk.CTkFrame(self, fg_color='transparent')  
        self.sections_frame.pack(fill="both", expand=True, padx=20, pady=10)


        self.sections_frame.grid_columnconfigure((0, 1, 2), weight=1, uniform="equal")
        self.sections_frame.grid_rowconfigure((0, 1, 2), weight=1, uniform="equal")


        threading.Thread(target=self.load_data, daemon=True).start()

    def load_data(self):
        """Load data in a separate thread to avoid blocking the main UI."""
        load_dotenv()
        env_vars = dotenv_values(get_path(".env"))
        api_key = env_vars.get('API_KEY')
        try:

            self.data = get_data(api_key)
            self.update_dashboard_ui()  
        except Exception as e:
            print(f"Error loading data: {e}")

    def update_dashboard_ui(self):
        """Update the UI with the loaded data. This should be called after data is loaded."""
        self.controller.set_user_wallet()
        if self.data:
            self.create_text_section(self.sections_frame, "rewards", self.data['totalRewardsEarned'], "Total Rewards", 0, 0)
            self.create_text_section(self.sections_frame, "upload_icon", self.data['totalProcessedData'], "Total Preprocessed Data", 0, 1)
            self.create_text_section(self.sections_frame, "finetuned", f"{self.data['finetunedModel']} Times", "Finetuned Model", 0, 2,columnspan=2)
            # self.create_text_section(self.sections_frame, "wallet", self.controller.get_user_wallet(), "Wallet Address", 0, 3)
            self.create_text_section(self.sections_frame, "", "AGC Earned", self.data['totalRewardsEarned'], 1, 0, columnspan=2, rowspan=2)
            self.create_text_section(self.sections_frame, "upload_icon2", f"{self.data['totalProcessedData']} GB", "Total Decentralized Data", 1, 2)
            self.create_text_section(self.sections_frame, "last_login", f"First login: {self.data['firstLogin'].split('T')[0]}", f"Last login: {self.data['lastLogin'].split('T')[0]}", 2, 2,columnspan=2, login=True)
            self.create_text_section(self.sections_frame, "winner", "You finished 1 day ago", "Competition will finish in 2 days", 1, 3)

    def create_text_section(self, parent, icon_name, value, label, row, col, columnspan=1, rowspan=1, login=False):
        """Helper function to create a section with an icon, value, and label."""
        

        self.theme_mode = ctk.get_appearance_mode()  
        
        self.fg_color = [COLORS["card_bg"]['light'], COLORS["card_bg"]['dark']]
        self.text_color = [COLORS["card_txt_color"]['light'], COLORS["card_txt_color"]['dark']]

        section_frame = ctk.CTkFrame(parent, fg_color=self.fg_color )  
        section_frame.grid(row=row, column=col, padx=10, pady=10, sticky="nsew", columnspan=columnspan, rowspan=rowspan)


        if icon_name:
            try:
                icon_photo = load_icon_ld(icon_name=icon_name, Image_size=40, ctkImage_size=40)
                icon_label = ctk.CTkLabel(section_frame, image=icon_photo, text="", fg_color=self.fg_color )
                icon_label.pack(pady=5)
            except Exception as e:
                print(f"Error loading icon {icon_name}: {e}")

 
        if value:
            if not login:
                value_label = ctk.CTkLabel(section_frame, text=value, text_color=self.text_color, font=("Arial", 13, "bold"), fg_color=self.fg_color)
                value_label.pack(pady=1)
            else:
                value_label = ctk.CTkLabel(section_frame, text=value, text_color=self.text_color, font=("Arial", 16), fg_color=self.fg_color)
                value_label.pack(pady=5)
                label_label = ctk.CTkLabel(section_frame, text=label, text_color=self.text_color, font=("Arial", 16), fg_color=self.fg_color)
                label_label.pack(pady=5)


        if label and not login:
            label_label = ctk.CTkLabel(section_frame, text=label, text_color=self.text_color, font=("Arial", 18), fg_color=self.fg_color)
            label_label.pack(pady=5)

        