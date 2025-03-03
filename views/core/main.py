import customtkinter as ctk
from .header import Header
from .sidebar import Sidebar
from .footer import Footer
from config import COLORS  

class MainContent(ctk.CTkFrame):
    def __init__(self, master, switch_content, controller):
        super().__init__(master)
        self.switch_content = switch_content
        self.controller = controller

        self.header = None
        self.sidebar = None
        self.footer = None
        self.main_area = ctk.CTkFrame(self, fg_color='transparent')
        self.main_area.grid(row=1, column=0, padx=20, pady=20, sticky="nsew", columnspan=2)

        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(1, weight=1)

        self.create_widgets(is_logged_in=False)

    def create_widgets(self, is_logged_in):
        self.clear_main_area()

        if is_logged_in:
            if not self.header:
                self.header = Header(self, self.switch_content)
            self.header.grid(row=0, column=0, columnspan=2, sticky="nsew")
            
            if not self.sidebar:
                self.sidebar = Sidebar(self, self.switch_content, self.controller)
            self.sidebar.grid(row=1, column=0, sticky="nsw")

            self.main_area.grid(row=1, column=1, padx=20, pady=20, sticky="nsew")

            if not self.footer:
                self.footer = Footer(self)
            self.footer.grid(row=2, column=0, columnspan=2, sticky="nsew")

        else:
            if self.header:
                self.header.grid_forget()

            if self.sidebar:
                self.sidebar.grid_forget()

            
            

            self.main_area.grid(row=1, column=0, padx=20, pady=20, sticky="nsew", columnspan=2)

    def clear_main_area(self):
        """Clears all widgets from the main content area."""
        for widget in self.main_area.winfo_children():
            widget.destroy()

    def update_main_content(self, content_frame, *args):
        """Updates the main content area with the specified content frame."""
        self.clear_main_area()  
        if args:
            content_frame(self.main_area, *args).pack(fill="both", expand=True)
        else:
            content_frame(self.main_area).pack(fill="both", expand=True)

    def show_main_interface(self):
        """Displays the main interface with sidebar and other widgets."""
        self.create_widgets(is_logged_in=True)  
