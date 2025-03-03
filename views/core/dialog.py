
import customtkinter as ctk


class CustomDialog(ctk.CTkToplevel):
    def __init__(self, parent, title="Information", message="Are you sure?"):
        super().__init__(parent, fg_color="#1B1E23")
        self.title(title)
        self.geometry("300x150")
        
        self.label = ctk.CTkLabel(self, text=message)
        self.label.pack(pady=20)
        

        self.user_response = None


        self.yes_button = ctk.CTkButton(self, text="Yes", command=self.yes_pressed)
        self.yes_button.pack(side="left", padx=20, pady=20)
        

        self.no_button = ctk.CTkButton(self, text="No", command=self.no_pressed)
        self.no_button.pack(side="right", padx=20, pady=20)

    def yes_pressed(self):
        self.user_response = "Yes"
        self.destroy()

    def no_pressed(self):
        self.user_response = "No"
        self.destroy() 