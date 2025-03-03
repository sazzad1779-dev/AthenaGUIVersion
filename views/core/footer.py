import customtkinter as ctk
from config import COLORS, TEXTS

class Footer(ctk.CTkFrame):

    
    def __init__(self, master):
        super().__init__(master, height=30)#, fg_color=COLORS["footer_bg"]) 
        self.pack_propagate(False)  
        self.create_widgets()

    def create_widgets(self):
        footer_label = ctk.CTkLabel(
            self,
            text=TEXTS["footer_text"],  
            # text_color=COLORS["footer_fg"],  
            font=("Arial", 12) 
        )
        footer_label.pack(pady=10) 
