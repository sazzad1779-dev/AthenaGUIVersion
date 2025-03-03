import customtkinter as ctk
from utils.helpers import load_icon_ld
from config import APP_NAME
from dotenv import load_dotenv, dotenv_values
from utils.helpers import get_path
from views.screens.notification_update import NotificationUpdater
import os
load_dotenv()
class Header(ctk.CTkFrame):
    def __init__(self, master, switch_content):
        super().__init__(master, corner_radius=0, height=68, fg_color=['#DADBDB', 'black'])
        self.pack_propagate(False)
        self.switch_content = switch_content
        self.create_header()

    def create_header(self):
        # Logo and App Name
        logo_text_frame = ctk.CTkFrame(self, fg_color='transparent')
        logo_text_frame.pack(side="left", padx=20, pady=10)

        try:
            # Load logo image
            logo_photo = load_icon_ld(icon_name="logo", Image_size=80, ctkImage_size=50)
            logo_label = ctk.CTkLabel(logo_text_frame, image=logo_photo, text="")
            logo_label.pack(side="left", padx=10)
        except Exception as e:
            print(f"Error loading logo: {e}")

        # Display App Name
        ctk.CTkLabel(logo_text_frame, text=APP_NAME, font=("Arial", 24, "bold")).pack(side="left", padx=10)

        # User Info Frame (right side)
        user_info_frame = ctk.CTkFrame(self, fg_color="transparent")
        user_info_frame.pack(side="right", padx=20, pady=10)

        try:
            
            # Load notification icon
            notification_photo = load_icon_ld(icon_name="notification", Image_size=25, ctkImage_size=25)
            notification_label = ctk.CTkLabel(user_info_frame, image=notification_photo, text="")
            notification_label.pack(side="left", padx=15, pady=10)
            NotificationUpdater(self, user_info_frame, notification_label)
            # Bind click event to profile image
            notification_label.bind("<Button-1>", self.on_notification_click)
            
        except Exception as e:
            print(f"Error loading notification icon: {e}")

        try:
            # Load profile icon
            
            self.profile_photo = load_icon_ld(icon_name="profile_icon", Image_size=25, ctkImage_size=25, profile=True, circular=True)
            self.profile_label = ctk.CTkLabel(user_info_frame, image=self.profile_photo, text="")
            self.profile_label.pack(side="left", padx=5, pady=10)
            # Bind click event to profile image
            self.profile_label.bind("<Button-1>", self.on_profile_click)
        except Exception as e:
            print(f"Error loading profile icon: {e}")

        # User Name Label (with click event binding)
        env_vars = dotenv_values(get_path(".env"))
        user_name = env_vars.get('USER_NAME')
        self.name_label = ctk.CTkLabel(user_info_frame, text=user_name, font=("Arial", 18))
        self.name_label.pack(side="left", padx=5, pady=10)
        self.name_label.bind("<Button-1>", self.on_profile_click)

    def on_profile_click(self, event):
        # Switch to the profile screen when profile icon or name is clicked
        self.switch_content("profile")
    def on_notification_click(self, event):
        # Switch to the profile screen when profile icon or name is clicked
        self.switch_content("notification")
        
