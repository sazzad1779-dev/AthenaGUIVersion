import customtkinter as ctk
import threading
import webbrowser
from controllers.handle_api_request import handle_post_request
from utils.helpers import load_icon_ld, load_icon
from config import ICONS
class LoginFrame(ctk.CTkFrame):
    def __init__(self, parent, switch_content, controller):
        super().__init__(parent, fg_color="#252B36")
        self.switch_content = switch_content
        self.controller = controller  # Store the controller reference

        # Flag for checking if an operation is in progress
        self.operation_in_progress = False

        # Main frame
        self.main_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.main_frame.pack(fill="both", expand=True, padx=5, pady=5)

        # Card frame with fixed size, dark background
        self.card_frame = ctk.CTkFrame(self.main_frame, fg_color="#343A46", width=450, height=850)
        self.card_frame.pack_propagate(False)  # Prevent resizing based on content
        self.card_frame.pack(side="top", anchor="n", pady=5)

        # Create logo section and form section
        self.create_logo_section()
        self.create_form_section()

    def create_logo_section(self):
        """Create the logo section in the login form."""
        logo_frame = ctk.CTkFrame(self.card_frame, fg_color="transparent")
        logo_frame.pack(pady=30)

        # Logo
        logo_image = load_icon_ld(icon_name="logo", Image_size=120, ctkImage_size=120)
        logo_label = ctk.CTkLabel(logo_frame, text="", image=logo_image, fg_color="transparent")
        logo_label.pack(pady=10)

        # Logo text
        light_img_path = ICONS["logo_text"]["light"]
        image = load_icon(light_img_path, 500)
        logo_txt = ctk.CTkImage(light_image=image, dark_image=image, size=(200, 40))
        logo_txt_label = ctk.CTkLabel(logo_frame, text="", image=logo_txt, fg_color="transparent")
        logo_txt_label.pack(pady=(0, 10))

        # Login title
        login_label = ctk.CTkLabel(logo_frame, text="Login or Sign up", text_color="#eaeaea", font=("Arial", 19, "bold"))
        login_label.pack()

    def create_form_section(self):
        """Create the form section for email input and continue button."""
        form_frame = ctk.CTkFrame(self.card_frame, fg_color="transparent")
        form_frame.pack(pady=(10, 1))

        # Email label
        email_label = ctk.CTkLabel(form_frame, text="Your Email", text_color="#d1cece", font=("Arial", 14))
        email_label.pack(anchor="w", padx=10, pady=1)

        # Email entry
        self.email_entry = ctk.CTkEntry(form_frame, font=("Arial", 14), width=300, height=42, fg_color="#252B36", border_color="#3f3f3f", text_color="white")
        self.email_entry.pack(padx=10, pady=1)
        self.add_placeholder(self.email_entry, "Enter your email")

        # Error label for validation messages
        self.error_label = ctk.CTkLabel(self.card_frame, text="", text_color="red", font=("Arial", 12), wraplength=300)
        self.error_label.pack(pady=1)

        # Continue button
        self.continue_button = ctk.CTkButton(
            self.card_frame,
            text="Continue",
            font=("Arial", 16, "bold"),
            width=300,
            height=40,
            fg_color="#1F6AA5",
            text_color="white",
            hover_color="#144D73",
            corner_radius=10,
            command=self.on_continue
        )
        self.continue_button.pack(pady=5)

        # Signup section
        self.create_signup_section()

    def create_signup_section(self):
        """Create the sign-up section with a clickable link."""
        signup_frame = ctk.CTkFrame(self.card_frame, fg_color="#343A46")
        signup_frame.pack(pady=10)

        # "Don't have an account?" label
        info_label = ctk.CTkLabel(signup_frame, text="Don't have an account?", text_color="#d1cece", font=("Arial", 13))
        info_label.pack(anchor="nw",side="left", padx=5)

        # "Sign up" clickable label
        signup_label = ctk.CTkLabel(signup_frame, text="Sign up", text_color="#2e99ee", cursor="hand2", font=("Arial", 13, "underline"))
        signup_label.pack(side="left")
        signup_label.bind("<Button-1>", lambda e: webbrowser.open("https://test.devolvedai.com/auth"))

    def on_continue(self):
        """Handle the continue button press for email verification."""
        email = self.email_entry.get()
        if not email or email == "Enter your email":
            self.error_label.configure(text="Email is required.", text_color="red")
        else:
            self.continue_with_email(email)

    def check_email_async(self, email, callback):
        """Email validation with threading."""
        self.operation_in_progress = True

        def task():
            try:
                API_NAME = "EXISTS_LOGIN_URL"
                payload = {"email": email}
                response = handle_post_request(API_NAME=API_NAME, data=payload)
                if response and isinstance(response, dict):
                    if 'data' in response and response['data'].get('status') == 200 and response['data'].get('success'):
                        if response['data'].get('stage') =="link":
                            self.after(0, lambda: callback(False,"Please sign up first, check your mail."))
                        else:
                            self.after(0, lambda: callback(True, response['data'].get('message', "Email check successful")))
                    else:
                        self.after(0, lambda: callback(False, "Please give valid email."))
                else:
                    self.after(0, lambda: callback(False, f"Unexpected response: {response}"))
            except Exception as e:
                self.after(0, lambda: callback(False, f"An error occurred: {str(e)}"))

        threading.Thread(target=task).start()

    def continue_with_email(self, email):
        """Continue with the email verification."""
        def on_email_check_complete(success, message):
            self.operation_in_progress = False
            try:
                if success:
                    if self.error_label.winfo_exists():
                        self.error_label.configure(text="Email verified. Proceeding to next step.", text_color="green")
                    # Switch to EmailExistsFrame upon successful email verification
                    self.controller.email = email
                    self.switch_content_to_email_exists()
                else:
                    if self.error_label.winfo_exists():
                        self.error_label.configure(text=message, text_color="red")
                if self.continue_button.winfo_exists():
                    self.continue_button.configure(state="normal")
            except ctk.TclError:
                print("Widget no longer exists.")

        self.continue_button.configure(state="disabled")
        self.check_email_async(email, on_email_check_complete)

    def add_placeholder(self, entry, placeholder_text):
        """Add placeholder text to an entry widget."""
        entry.insert(0, placeholder_text)
        entry.configure(text_color="grey")

        def on_focus_in(event):
            if entry.get() == placeholder_text:
                entry.delete(0, ctk.END)
                entry.configure(text_color="white")

        def on_focus_out(event):
            if entry.get() == "":
                entry.insert(0, placeholder_text)
                entry.configure(text_color="grey")

        entry.bind("<FocusIn>", on_focus_in)
        entry.bind("<FocusOut>", on_focus_out)

    def switch_content_to_email_exists(self):
        """Switch content to the EmailExistsFrame after email validation."""
        self.pack_forget() 
        self.switch_content("login_exists")


