#library
import sys, os

# Fix for fileno() error when running in PyInstaller
if getattr(sys, 'frozen', False):
    sys.stdin = open(os.devnull)
import customtkinter as ctk
# main menu
from views.screens.dashboard import DashboardFrame
from views.screens.connect_wallet import ConnectWalletFrame
from views.screens.competition import CompetitionFrame
from views.screens.terms import TermsFrame
from views.screens.competition_overview import CompetitionOverviewFrame
from views.authentication.login import LoginFrame
from views.authentication.exists import EmailExistsFrame
#nav menu 
from views.screens.notification import NotificationFrame
from views.screens.profile import ProfileFrame
# submenu
from views.screens.system_check import SystemInfoFrame
from views.screens.system_check_docker import DockerCheckingFrame
from views.screens.load_data import LoadDataFrame
from views.screens.preprocessing import PreprocessingFrame
from views.screens.preprocessing_prograss import PreprocessingProgressFrame
from views.screens.finetuning import FinetuningFrame
from views.screens.evaluation import EvaluationFrame
from views.screens.history import HistoryFrame
from views.screens.submit import SubmitFrame
# utils
from views.core.main import MainContent
from controllers.controller import Controller
from config import APP_NAME, WINDOW_SIZE
from controllers.remove_session import main
from controllers import api_key_valid_checker
import os
from utils.helpers import load_icon_ld,get_asset_path, get_path
from dotenv import dotenv_values

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title(APP_NAME)  
        self.geometry(f"{WINDOW_SIZE}+150+50")
        self.controller = Controller()
        self.controller.set_user_info()
        self.controller.set_user_wallet()
        self.main_content = MainContent(self, self.switch_content,self.controller)
        self.main_content.pack(fill="both", expand=True)
        self.switch_content("login")

    def profile_set(self):
        if hasattr(self.main_content, 'header') and hasattr(self.main_content.header, 'profile_label'):
            # Update profile image
            self.main_content.header.profile_label.configure(image=load_icon_ld(icon_name="profile_icon", Image_size=25, ctkImage_size=25, profile=True, circular=True))
        if hasattr(self.main_content.header, 'name_label'):
            # Update the name label
            current_info = self.controller.get_user_info()
            self.main_content.header.name_label.configure(text=current_info["Name"])

    def switch_content(self, content_name):
        """Switches the content in the main area based on content_name."""
        self.profile_set()

        if content_name=='login' and api_key_valid_checker.main():
            self.switch_content('dashboard')
        elif content_name == "login":
            self.main_content.create_widgets(is_logged_in=False)
            self.main_content.update_main_content(LoginFrame, self.switch_content, self.controller)
        elif content_name == 'login_exists':
            self.main_content.clear_main_area() 
            self.main_content.create_widgets(is_logged_in=False)
            self.main_content.update_main_content(EmailExistsFrame, self.switch_content, self.controller)
        elif content_name == "logout":
            self.main_content.clear_main_area()  
            main()
            self.main_content.create_widgets(is_logged_in=False) 
            self.main_content.update_main_content(LoginFrame, self.switch_content, self.controller)
        else:
            self.main_content.show_main_interface()
            frame_mapping = {
                # "connect_wallet": (ConnectWalletFrame, self.main_content.sidebar.connection_btn),
                "dashboard": (DashboardFrame, self.main_content.sidebar.dashboard_btn),
                "competition": (CompetitionFrame, self.main_content.sidebar.competition_btn), 
                "terms": (TermsFrame, self.main_content.sidebar.competition_btn),
                "overview": (CompetitionOverviewFrame, self.main_content.sidebar.competition_btn),
                "system_check": (SystemInfoFrame, self.main_content.sidebar.system_check_btn),
                "system_check_docker": (DockerCheckingFrame, self.main_content.sidebar.system_check_btn),
                "load_dataset": (LoadDataFrame, self.main_content.sidebar.load_dataset_btn),
                "preprocessing": (PreprocessingFrame, self.main_content.sidebar.preprocessing_btn),
                "preprocessing_progress": (PreprocessingProgressFrame, self.main_content.sidebar.preprocessing_btn),
                # "finetuning": (FinetuningFrame, self.main_content.sidebar.finetuning_btn),
                "evaluation": (EvaluationFrame, self.main_content.sidebar.evaluation_btn),
                "profile": (ProfileFrame, None),
                "notification": (NotificationFrame, None),
                "show_history": (HistoryFrame, self.main_content.sidebar.history_btn),
                "submit": (SubmitFrame, self.main_content.sidebar.evaluation_btn),
            }
            if content_name in frame_mapping:
                frame_class, sidebar_class = frame_mapping[content_name]
                # if content_name == "connect_wallet":
                #     self.main_content.update_main_content(frame_class, self.switch_content, self.controller, self.main_content.sidebar.competition_btn)

                # else:
                self.main_content.update_main_content(frame_class, self.switch_content, self.controller)
                if sidebar_class:
                    self.main_content.sidebar.select_button(sidebar_class)
                    
        # env_vars = dotenv_values(get_path(".env"))
        # if env_vars['ACCOUNT_INFO'] != 'None':
        #     self.main_content.sidebar.competition_btn.configure(state="normal")

if __name__ == "__main__":
    ctk.set_default_color_theme(get_asset_path("json/color_combination.json"))
    ctk.set_appearance_mode("dark")
    app = App()
    app.minsize(1280, 668)  # Set the minimum window size
    app.mainloop()