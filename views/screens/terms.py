import customtkinter as ctk

# Example competition terms data
terms_info = {
    "name": "Competition #2221013423",
    "rules": """
    Dummy rules
    1. All code must be written from scratch.
    2. Plagiarism of code is strictly prohibited.
    3. Teams are allowed with a maximum of 4 members.
    4. All submissions must be made by the 10th of October.
    """,
    "system_requirements": """
    - Minimum 8GB RAM
    - Minimum 20GB disk space
    - Any modern processor (i5 or equivalent)
    - Python 3.7+ installed
    """,
    "dataset_regulation": """
    - Only publicly available datasets can be used.
    - No proprietary or confidential data should be shared.
    - Datasets should follow ethical guidelines and must not contain PII (Personally Identifiable Information).
    """,
}

class TermsFrame(ctk.CTkFrame):

    def __init__(self, master, switch_content=None, controller=None):
        super().__init__(master)
        self.terms_info = terms_info
        self.switch_content=switch_content

        # Terms & Conditions Title
        self.name_label = ctk.CTkLabel(self, text=f"Terms & Conditions: {self.terms_info['name']}", font=("Arial", 20, "bold"))
        self.name_label.pack(pady=10)

        # Rules Section
        self.rules_label = ctk.CTkLabel(self, text=f"Rules:", font=("Arial", 15))
        self.rules_label.pack(anchor="w", pady=5, padx=10)
        self.rules_description = ctk.CTkLabel(self, text=f"{self.terms_info['rules']}", font=("Arial", 12), wraplength=500, justify="left")
        self.rules_description.pack(anchor="w", pady=5, padx=30)

        # System Requirements Section
        self.system_label = ctk.CTkLabel(self, text=f"System Requirements:", font=("Arial", 15))
        self.system_label.pack(anchor="w", pady=10, padx=10)
        self.system_description = ctk.CTkLabel(self, text=f"{self.terms_info['system_requirements']}", font=("Arial", 12), wraplength=500, justify="left")
        self.system_description.pack(anchor="w", pady=5, padx=30)

        # Dataset Regulations Section
        self.dataset_label = ctk.CTkLabel(self, text=f"Dataset Regulations:", font=("Arial", 15))
        self.dataset_label.pack(anchor="w", pady=10, padx=10)
        self.dataset_description = ctk.CTkLabel(self, text=f"{self.terms_info['dataset_regulation']}", font=("Arial", 12), wraplength=500, justify="left")
        self.dataset_description.pack(anchor="w", pady=5, padx=30)        
        back_button = ctk.CTkButton(self, text="Back", 
                                                      command=self.back_action)
        back_button.pack(anchor= "center",side="bottom", padx=10,pady=20)
    def back_action(self):
        self.pack_forget()
        self.switch_content("competition")

