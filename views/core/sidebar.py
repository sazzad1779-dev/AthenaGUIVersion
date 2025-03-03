import customtkinter as ctk
from utils.helpers import get_asset_path, load_icon_ld, AnimatedGIF
from config import SIDEBAR_WIDTH
from dotenv import dotenv_values, load_dotenv
from utils.helpers import get_path

class SidebarButton(ctk.CTkButton):
    def __init__(self, parent, text, icon=None, animated=False, command=None, *args, **kwargs):
        super().__init__(parent, text=text, image=icon, anchor="w", command=command, *args, **kwargs)
        self.configure(fg_color="transparent", font=("", 13, "bold"), corner_radius=5)

        # Load the static icon and animated GIF if animation is enabled
        self.static_icon = icon
        self.animated = animated
        if animated:
            self.light_gif = AnimatedGIF(get_asset_path("icons_new/Dots3.gif"))
            self.dark_gif = AnimatedGIF(get_asset_path("icons_new/Dots3_d.gif"))
        self.selected = False
        self.animating = False

    def select(self):
        """Start animating the button icon (GIF) when selected, if animation is enabled."""
        if not self.selected:
            self.selected = True
            self.configure(fg_color=("#e1e6ea", "#343A48"))  # Change background color
            if self.animated:
                self.start_animation()

    def deselect(self):
        """Revert to the static icon when deselected."""
        if self.selected:
            self.selected = False
            self.animating = False
            if self.animated:
                self.light_gif.reset()  # Reset light gif
                self.dark_gif.reset()  # Reset dark gif
            self.configure(fg_color="transparent", image=self.static_icon)  # Revert to static icon

    def start_animation(self):
        """Start the animation loop to cycle through GIF frames."""
        self.animating = True
        self.update_animation()

    def update_animation(self):
        """Update the icon with the next frame of the correct GIF based on theme."""
        if self.animating:
            if ctk.get_appearance_mode() == "Dark":
                next_frame = self.dark_gif.get_next_frame()  # Get next frame for dark theme
            else:
                next_frame = self.light_gif.get_next_frame()  # Get next frame for light theme
            self.configure(image=next_frame)
            self.after(100, self.update_animation)  # Repeat after 100ms to get the next frame


class Sidebar(ctk.CTkFrame):
    def __init__(self, master, switch_content,controller):
        super().__init__(master, width=SIDEBAR_WIDTH)
        self.controller = controller
        self.pack_propagate(False)
        self.switch_content = switch_content
        self.active_button = None  # Track the currently active button
    
        self.button_create()
        

    def button_create(self):
        load_dotenv()
        env_vars = dotenv_values(get_path('.env'))
        ACCOUNT_INFO = env_vars.get('ACCOUNT_INFO')
        # Connection Button (Static)
        # self.connection_btn = SidebarButton(
        #     self, 
        #     text="Connect Wallet", 
        #     icon=load_icon_ld(icon_name="wallet", Image_size=24, ctkImage_size=24), 
        #     command=self.connect_wallet
        # )
        # self.connection_btn.pack(fill="x", padx=10, pady=5)

        # Dashboard Button (Static)
        self.dashboard_btn = SidebarButton(
            self, 
            text="Dashboard", 
            icon=load_icon_ld(icon_name="dashboard", Image_size=24, ctkImage_size=24), 
            command=self.dashboard_action
        )
        self.dashboard_btn.pack(fill="x", padx=10, pady=5)

        # history Button (Static)
        self.competition_btn = SidebarButton(
            self, 
            text="Competition", 
            icon=load_icon_ld(icon_name="competition", Image_size=24, ctkImage_size=24), 
            command=self.competition_action
        )
        self.competition_btn.pack(fill="x", padx=10, pady=5)
        # if ACCOUNT_INFO != 'None':
        self.competition_btn.configure(state="normal")  
        # else:
        #     self.competition_btn.configure(state="disabled")  
        # Model Training Button (Static)
        self.model_training_btn = SidebarButton(
            self, 
            text="Model Training", 
            icon=load_icon_ld(icon_name="Training_model", Image_size=24, ctkImage_size=24), 
          
        )
        self.model_training_btn.pack(fill="x", padx=10, pady=5)
        self.model_training_btn.configure(state='disabled')

        # Submenu buttons under Model Training (Animation applied to all)
        self.system_check_btn = SidebarButton(
            self, 
            text="System Checking", 
            icon=load_icon_ld(icon_name="dot", Image_size=24, ctkImage_size=24), 
            command=self.system_check_action,
            animated=True  # Enable animation for this button
        )
        self.system_check_btn.pack(fill="x", padx=25, pady=2)
        self.system_check_btn.configure(state="disabled")  # Enable the first submenu button

        # Preprocessing Button (Animated)
        self.load_dataset_btn = SidebarButton(
            self, 
            text="Load Dataset", 
            icon=load_icon_ld(icon_name="dot", Image_size=24, ctkImage_size=24), 
            command=self.load_dataset_action,
            animated=True  # Enable animation for this button
        )
        self.load_dataset_btn.pack(fill="x", padx=25, pady=2)
        self.load_dataset_btn.configure(state="disabled")  # Initially disabled

        # Preprocessing Button (Animated)
        self.preprocessing_btn = SidebarButton(
            self, 
            text="Processing", 
            icon=load_icon_ld(icon_name="dot", Image_size=24, ctkImage_size=24), 
            command=self.preprocessing_action,
            animated=True  # Enable animation for this button
        )
        self.preprocessing_btn.pack(fill="x", padx=25, pady=2)
        self.preprocessing_btn.configure(state="disabled")  # Enable the first submenu button

        # # Finetuning Button (Animated)
        # self.finetuning_btn = SidebarButton(
        #     self, 
        #     text="Finetuning", 
        #     icon=load_icon_ld(icon_name="dot", Image_size=24, ctkImage_size=24), 
        #     command=self.finetuning_action,
        #     animated=True  # Enable animation for this button
        # )
        # self.finetuning_btn.pack(fill="x", padx=25, pady=2)
        # self.finetuning_btn.configure(state="disabled")  # Enable the first submenu button

        # Evaluation Button (Animated)
        self.evaluation_btn = SidebarButton(
            self, 
            text="Evaluation", 
            icon=load_icon_ld(icon_name="dot", Image_size=24, ctkImage_size=24), 
            command=self.evaluation_action,
            animated=True  # Enable animation for this button
        )
        self.evaluation_btn.pack(fill="x", padx=25, pady=2)
        self.evaluation_btn.configure(state="disabled")  # Enable the first submenu button

        # history Button (Static)
        self.history_btn = SidebarButton(
            self, 
            text="Show History", 
            icon=load_icon_ld(icon_name="history", Image_size=24, ctkImage_size=24), 
            command=self.history_action
        )
        self.history_btn.pack(fill="x", padx=10, pady=5)
        

        # Logout Button (Static)
        self.logout_btn = SidebarButton(
            self, 
            text="LogOut", 
            icon=load_icon_ld(icon_name="logout", Image_size=24, ctkImage_size=24), 
            command=self.logout_action
        )
        self.logout_btn.pack(fill="x", padx=10, pady=5)

        # Appearance mode menu
        self.appearance_mode_menu = ctk.CTkOptionMenu(
            self, 
            values=["System", "Light", "Dark"], 
            command=self.change_appearance_mode_event, 
            anchor='sw'
        )
        self.appearance_mode_menu.pack(side="bottom", padx=15, pady=15, anchor="w")

        # Restore the selected button state if it exists in the controller
        self.restore_active_button()

    def restore_active_button(self):
        """Restore the active button when switching content."""
        active_color, active_name = self.controller.get_active_button_info()
        if active_name == "Dashboard":
            self.select_button(self.dashboard_btn)
        # elif active_name == "Connect Wallet":
        #     self.select_button(self.connection_btn)
        elif active_name == "Competition":
            self.select_button(self.competition_btn)
        elif active_name == "System Checking":
            self.select_button(self.system_check_btn)
        elif active_name == "Load Dataset":
            self.select_button(self.load_dataset_btn)
        elif active_name == "Preprocessing":
            self.select_button(self.preprocessing_btn)
        # elif active_name == "Finetuning":
        #     self.select_button(self.finetuning_btn)
        elif active_name == " Show History":
            self.select_button(self.history_btn)
        elif active_name == "Evaluation":
            self.select_button(self.evaluation_btn)

    def select_button(self, btn):
        """Select the given button and deselect the previous one."""

        if self.active_button and self.active_button != btn:
            # Deselect the currently active button
            self.active_button.deselect()
            self.update_button_states(self.active_button)
        if btn !="": 
        # Select the new button and store it as active
            btn.select()
            self.active_button = btn
            # Save active button info in the controller
            self.controller.set_active_button_info(btn.cget("fg_color"), btn.cget("text"))
            btn.configure(state="normal")


            if str(btn) == str(self.competition_btn) or str(btn) == str(self.dashboard_btn):#or str(btn) == str(self.connection_btn):
                pass
            else:
                self.model_training_btn.configure(state='normal')
            
            
  
        

    def update_button_states(self, selected_btn):
        """Enable/Disable buttons based on the selected button's hierarchy."""
        # Get the button list in the order of hierarchy
        buttons = [
            self.system_check_btn, 
            self.load_dataset_btn, 
            self.preprocessing_btn, 
            # self.finetuning_btn, 
            self.evaluation_btn
        ]
        if selected_btn in buttons:
            selected_btn.configure(state="disabled")

        
        
        
            
        
    # Button command methods
    def connect_wallet(self):
        self.switch_content("connect_wallet")

    def dashboard_action(self):
        self.switch_content("dashboard")
        
    def competition_action(self):
        self.switch_content("competition")

    def system_check_action(self):
        self.switch_content("system_check")

    def load_dataset_action(self):
        self.switch_content("load_dataset")

    def preprocessing_action(self):
        self.switch_content("preprocessing")

    # def finetuning_action(self):
    #     self.switch_content("finetuning")

    def evaluation_action(self):
        self.switch_content("evaluation")

    def history_action(self):
        self.switch_content("show_history")

    def logout_action(self):
        self.switch_content("logout")

    def change_appearance_mode_event(self, new_appearance_mode):
        ctk.set_appearance_mode(new_appearance_mode)
