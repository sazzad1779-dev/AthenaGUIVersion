import customtkinter as ctk
from config import COLORS
import threading
from controllers.log_controller import post


class SystemInfoFrame(ctk.CTkFrame):
    def __init__(self, master, switch_content=None, controller=None):
        super().__init__(master)
        self.controller = controller
        self.switch_content = switch_content

        # Configure the layout
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        # Global Title Label
        global_title = ctk.CTkLabel(self, text="System Configurations", font=("Arial", 24, "bold"))
        global_title.grid(row=0, column=0, pady=(3, 5), sticky="n")

        # Create a scrollable frame
        self.scrollable_frame = ctk.CTkScrollableFrame(self, width=700, height=500)
        self.scrollable_frame.grid(row=1, column=0, sticky="nsew", padx=20)

        # Create a container for buttons
        self.button_container = ctk.CTkFrame(self, fg_color="transparent")
        self.button_container.grid(row=2, column=0, sticky="ew", padx=20, pady=10)
        
        # Configure columns for centering
        self.button_container.grid_columnconfigure((0, 3), weight=1)  # Left and right space
        self.button_container.grid_columnconfigure((1, 2), weight=0)  # Buttons

        # Warning message (initially hidden)
        self.warning_label = ctk.CTkLabel(
            self.button_container,
            text="",
            font=("Arial", 14),
        )
        self.warning_label.grid(row=0, column=0, columnspan=4, pady=(0, 10))
        
        # Create Back button
        self.btn_Back = ctk.CTkButton(
            self.button_container,
            text="Back",
            font=("Calibri", 18, "bold"),
            command=self.back_action,
            width=150,
            height=50,
        )
        self.btn_Back.grid(row=1, column=1, padx=10)
        
        # Create Continue button (initially hidden)
        self.btn_Continue = ctk.CTkButton(
            self.button_container,
            text="Continue",
            font=("Calibri", 18, "bold"),
            command=self.start_preprocessing,
            width=150,
            height=50,
            state="disabled"  # Initially disabled
        )
        self.btn_Continue.grid(row=1, column=2, padx=10)

        # Call method to gather and display system info
        self.system_info_check()

    def back_action(self):
        self.switch_content("competition")

    def post_log_data(self,):
        post(self.data)

    def start_preprocessing(self):
      
        self.data = {
            "competitionId": self.controller.competition_id,
            "systemType":"windows",
            "activityType": "systemConfiguration",
            "activityData": 'Successfully, the user system configuration is perfect',
            }
        fetch_thread = threading.Thread(target=self.post_log_data)
        fetch_thread.start()
        self.switch_content("system_check_docker")

    def check_system_requirements(self):
        min_requirements = {
            'ram': 8,
            'cpu_cores': 4,
            'gpu_memory': 4
        }

        system_ram = float(self.system_info.get('RAM', '0').split()[0])
        cpu_cores = int(self.cpu_info.get('Total Cores', 0))
        gpu_memory = 0
        if self.gpu_info:
            gpu_memory = float(self.gpu_info[0].get('GPU Total Memory', '0').split()[0].split("MB")[0])/1024
        
        requirements_met = (
            system_ram >= min_requirements['ram'] and
            cpu_cores >= min_requirements['cpu_cores']  or 
            gpu_memory >= min_requirements['gpu_memory']
        )
        if not requirements_met:
            self.data = {
            "competitionId": self.controller.competition_id,
            "systemType":"windows",
            "activityType": "systemConfiguration",
            "activityData": 'Error, system requirements do not meet',
            }
            
            fetch_thread = threading.Thread(target=self.post_log_data)
            fetch_thread.start()

            self.warning_label.configure(text="⚠️ System requirements do not meet",text_color = "red")
            self.warning_label.grid()
            self.btn_Continue.configure(state="disabled")  # Disable Continue button
        else:
            self.warning_label.configure(text="✅ System requirements met", text_color="green")
            self.warning_label.grid()
            self.btn_Continue.configure(state="normal")  # Enable Continue button
        return requirements_met

    def system_info_check(self):
        self.system_info = self.controller.get_system_info()
        self.cpu_info = self.controller.get_cpu_info()
        self.gpu_info = self.controller.get_gpu_info()
        self.show_system_info()
        self.check_system_requirements()

    def show_system_info(self):
        row_num = 0

        # System Info Section
        system_info_title = ctk.CTkLabel(self.scrollable_frame, text="System Information", font=("Arial", 16, "bold"))
        system_info_title.grid(row=row_num, column=0, pady=(5, 10), padx=20, sticky="w")

        for key, value in self.system_info.items():
            key_label = ctk.CTkLabel(self.scrollable_frame, text=f"{key}:", font=("Arial", 14))
            value_label = ctk.CTkLabel(self.scrollable_frame, text=f"{value}", font=("Arial", 14))
            key_label.grid(row=row_num + 1, column=0, sticky="w", padx=10, pady=2)
            value_label.grid(row=row_num + 1, column=1, sticky="w", padx=10, pady=2)
            row_num += 1

        # CPU Info Section
        cpu_info_title = ctk.CTkLabel(self.scrollable_frame, text="CPU Information", font=("Arial", 16, "bold"))
        cpu_info_title.grid(row=row_num + 1, column=0, pady=10, padx=20, sticky="w")
        row_num += 1

        for key, value in self.cpu_info.items():
            key_label = ctk.CTkLabel(self.scrollable_frame, text=f"{key}:", font=("Arial", 14))
            value_label = ctk.CTkLabel(self.scrollable_frame, text=f"{value}", font=("Arial", 14))
            key_label.grid(row=row_num + 1, column=0, sticky="w", padx=10, pady=2)
            value_label.grid(row=row_num + 1, column=1, sticky="w", padx=10, pady=2)
            row_num += 1

        # GPU Info Section (if any)
        if self.gpu_info:
            gpu_info_title = ctk.CTkLabel(self.scrollable_frame, text="GPU Information", font=("Arial", 16, "bold"))
            gpu_info_title.grid(row=row_num + 1, column=0, pady=10, padx=20, sticky="w")
            row_num += 1

            for gpu_num in self.gpu_info:
                for key, value in gpu_num.items():
                    key_label = ctk.CTkLabel(self.scrollable_frame, text=f"{key}:", font=("Arial", 14))
                    value_label = ctk.CTkLabel(self.scrollable_frame, text=f"{value}", font=("Arial", 14))
                    key_label.grid(row=row_num + 1, column=0, sticky="w", padx=10, pady=2)
                    value_label.grid(row=row_num + 1, column=1, sticky="w", padx=10, pady=2)
                    row_num += 1
