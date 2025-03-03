import customtkinter as ctk
import threading
import webbrowser
from controllers.handle_api_request import handle_post_request, save_info_in_dotenv
from utils.helpers import load_icon_ld, load_icon, get_path
from config import ICONS
import os
from dotenv import dotenv_values 


class EmailExistsFrame(ctk.CTkFrame):
    def __init__(self, master, switch_content, controller):
        super().__init__(master, fg_color="#252B36")
        self.controller = controller
        self.switch_content = switch_content

        # Main card frame
        self.card_frame = ctk.CTkFrame(self, fg_color="#343A46", width=450, height=850)
        self.card_frame.pack_propagate(False)
        self.card_frame.pack(padx=50, pady=20, expand=True)

        # Create logo and form sections
        self.create_logo_section()
        self.create_form_section()

    def create_logo_section(self):
        """Create the logo section in the login form."""
        logo_frame = ctk.CTkFrame(self.card_frame, fg_color="transparent")
        logo_frame.pack(pady=(10,5))

        # Logo
        logo_image = load_icon_ld(icon_name="logo", Image_size=120, ctkImage_size=120)
        logo_label = ctk.CTkLabel(logo_frame, text="", image=logo_image, fg_color="transparent")
        logo_label.pack(pady=10)

        # Logo text
        light_img_path = ICONS["logo_text"]["light"]
        image = load_icon(light_img_path, 500)
        logo_txt = ctk.CTkImage(light_image=image, dark_image=image, size=(200, 40))
        logo_txt_label = ctk.CTkLabel(logo_frame, text="", image=logo_txt, fg_color="transparent")
        logo_txt_label.pack(pady=(0, 1))

    def create_form_section(self):
        """Create the form section for email, OTP, and password input."""
        form_frame = ctk.CTkFrame(self.card_frame, fg_color="transparent")
        form_frame.pack(pady=(5, 1))

        # Login title
        login_label = ctk.CTkLabel(form_frame, text="Login", text_color="#eaeaea", font=("Arial", 19, "bold"))
        login_label.pack(anchor = "w",pady=(10, 10))

        # Email entry (readonly)
        email_label = ctk.CTkLabel(form_frame, text="Your Email", font=("Arial", 14))
        email_label.pack(anchor="w", padx=10, pady=1)

        self.email_entry = ctk.CTkEntry(form_frame, font=("Arial", 14), width=300, height=42, text_color="gray", border_color="#3f3f3f", fg_color="#252B36", state="normal", )
        self.email_entry.pack(padx=10, pady=1)
        if self.controller.email:
            self.email_entry.insert(0,self.controller.email)
        else:
            self.email_entry.insert(0,"Email is not found")
        self.email_entry.configure(state="readonly")  # Make the email field readonly

        # OTP entry
        otp_label = ctk.CTkLabel(form_frame, text="OTP", font=("Arial", 14))
        otp_label.pack(anchor="w", padx=10, pady=1)

        self.otp_entry = OTPEntryWithButton(form_frame,controller=self.controller)
        self.otp_entry.pack(padx=10, pady=1, fill="x")

        # Password entry
        # password_label = ctk.CTkLabel(form_frame, text="Password", font=("Arial", 14))
        # password_label.pack(anchor="w", padx=10, pady=1)

        # self.password_entry = ctk.CTkEntry(form_frame, font=("Arial", 14), border_color="#3f3f3f", width=300, height=42, fg_color="#252B36", show="*")
        # self.password_entry.pack(padx=10, pady=1)

        # Message label for errors or success messages
        self.message_label = ctk.CTkLabel(self.card_frame, text="", font=("Arial", 14), text_color="white")
        self.message_label.pack(pady=1)
        # login button
        self.login_button = ctk.CTkButton(
            self.card_frame,
            text="Login",
            font=("Arial", 16, "bold"),
            width=300,
            height=40,
            fg_color="#1F6AA5",
            text_color="white",
            hover_color="#144D73",
            corner_radius=10,
            command=self.user_auth
        )
        
        self.login_button.pack(pady=1)
        
        # Back Button
        self.back_button = ctk.CTkButton(
            self.card_frame,
            text="Back",
            font=("Arial", 16, "bold"),
            width=300,
            height=40,
            fg_color="#252B36", #343A46",
            text_color="white",
            hover_color="#1f2c45",
            corner_radius=10,
            command=self.back_function
        )
        
        self.back_button.pack(pady=5, )

        # Forgot password section
        # self.create_forgot_password_section()
    def back_function(self):
        self.pack_forget()
        self.switch_content("login")
        
    # def create_forgot_password_section(self):
    #     """Create the forgot password section with a clickable link."""
    #     forgot_password_label = ctk.CTkLabel(self.card_frame, text="Forget Password?", font=("Arial", 13, "underline"),width=300, height=42, text_color="#2e99ee", cursor="hand2",anchor="w")
    #     forgot_password_label.pack(padx=10 ,pady=2)
    #     forgot_password_label.bind("<Button-1>", lambda e: self.reset_action())

    def reset_action(self):
        """Handle reset password asynchronously with API call and threading."""
        self.message_label.configure(text="")  # Clear previous messages

        def task():
            API_NAME = "RESET_PASSWORD_URL"
            env_vars = dotenv_values(get_path(".env"))
            REDIRECT_WEB_PAGE = env_vars.get("REDIRECT_WEB_URL")
            payload = {"email": self.controller.email}

            try:
                response = handle_post_request(API_NAME=API_NAME, data=payload)
                # Update UI and perform actions based on the API response
                if response and isinstance(response, dict):
                    if 'data' in response and response['data'].get('status') == 200:
                        self.after(0, lambda: webbrowser.open(f"{REDIRECT_WEB_PAGE}={self.controller.email}"))
                        self.after(0, lambda: self.on_reset_complete(True, "Reset link sent to your email!"))
                        self.after(2000, lambda: self.redirect_login_action())
                    else:
                        error_message = response.get('message') or response['data'].get('message', 'Unknown error occurred')
                        self.after(0, lambda: self.on_reset_complete(False, error_message))
                else:
                    self.after(0, lambda: self.on_reset_complete(False, "Invalid response from server"))

            except Exception as e:
                # Handle exceptions that occur during the API call
                self.after(0, lambda: self.on_reset_complete(False, f"An error occurred: {str(e)}"))

        # Start the task in a separate thread to avoid freezing the UI
        thread = threading.Thread(target=task)
        thread.start()

    def on_reset_complete(self, success, message):
        """Callback function after reset password action."""
        if success:
            self.message_label.configure(text=message, text_color="green")
        else:
            self.message_label.configure(text=message, text_color="red")

    def authenticate_async(self, otp, callback):
        """Authenticate user asynchronously."""
        def task():
            try:
                API_NAME = "LOGIN_URL"
                payload = {"otp": otp, "email": self.controller.email,}
                response = handle_post_request(API_NAME=API_NAME, data=payload)

                if response and isinstance(response, dict):
                    if 'data' in response and response['data'].get('status') == 200:
                        token = response['data']['user']['token']
                        name =  response['data']['user']['name']
                        email_info =  response['data']['user']['email']
                        save_info_in_dotenv("API_KEY",token)
                        self.after(0, lambda: callback(True, "Login successful!"))
                        save_info_in_dotenv("USER_NAME",name)
                        save_info_in_dotenv("USER_EMAIL",email_info)
                        self.controller.extra_user_info_collect()
                        self.controller.set_user_info()
                        self.after(200, lambda: self.dashboard_action())
                    else:
                        
                        self.after(0, lambda: callback(False, "OTP is not matching"))
                else:
                    self.after(0, lambda: callback(False, f"Invalid response from server: {response}"))
            except Exception as e:
                self.after(0, lambda: callback(False, f"An error occurred: {str(e)}"))

        thread = threading.Thread(target=task)
        thread.start()

    def user_auth(self):
        """Authenticate user by checking OTP and password."""
        self.login_button.configure(state="disabled")
        self.message_label.configure(text="")  # Clear previous messages
        otp_value = self.otp_entry.get()
        # password_value = self.password_entry.get()

        if otp_value and otp_value != "Enter OTP":
            self.authenticate_async(otp_value, self.on_auth_complete)
        else:
            self.message_label.configure(text="Please provide OTP ", text_color="red")
            self.login_button.configure(state="normal")

    def on_auth_complete(self, success, message):
        """Callback function after authentication."""
        if success:
            self.message_label.configure(text="Login successful!", text_color="white")
        else:
            self.message_label.configure(text=message, text_color="red")
        self.login_button.configure(state="normal")

    def dashboard_action(self):
        """Switch content to the dashboard after login validation."""
        if self.winfo_exists():
            self.pack_forget()  
            self.switch_content("dashboard")

    def redirect_login_action(self):
        """Switch content to the login screen after reset action."""
        if self.winfo_exists():  # Ensure the frame still exists
            self.pack_forget()  # Hide the current frame
            self.switch_content("login")  # Switch to login frame

class OTPEntryWithButton(ctk.CTkFrame):
    """Custom OTP entry widget with a resend button."""
    def __init__(self, master, controller=None, **kwargs):
        super().__init__(master, **kwargs)
        self.configure(fg_color="transparent")
        self.controller = controller

        self.entry = ctk.CTkEntry(self, font=("Arial", 14), border_color="#3f3f3f", width=240, height=40, fg_color="#252B36")
        self.entry.pack(side="left", fill="both", expand=True)

        self.button = ctk.CTkButton(self, text="1", width=40, height=40, command=self.resend_otp)
        self.button.pack(side="right", padx=(2, 0))

        self.start_timer()

    def start_timer(self):
        self.countdown = 180
        self.update_timer()

    def update_timer(self):
        if self.countdown > 0:
            # Calculate minutes and seconds
            minutes = self.countdown // 60
            seconds = self.countdown % 60
            formatted_time = f"{minutes:02d}:{seconds:02d}"  # Format as MM:SS

            # Update the button text with the formatted time
            self.button.configure(text=formatted_time, state="disabled", fg_color="#1C5F94", text_color="#cccfca")
            self.countdown -= 1
            self.after(1000, self.update_timer)
        else:
            # When countdown reaches zero, enable the button and reset the text
            self.button.configure(text="Resend", state="normal")

    def resend_otp(self):
        """Handle the resend OTP functionality."""
        self.button.configure(state="disabled")
        print("Resending OTP...")

        def task():
            API_NAME = "RESEND_OTP_URL"
            payload = {"email": self.controller.email}

            try:
                response = handle_post_request(API_NAME=API_NAME, data=payload)
                # Process response
                if response and isinstance(response, dict):
                    if 'data' in response and response['data'].get('status') == 200:
                        self.after(0, lambda: print("OTP sent successfully!"))
                    else:
                        error_message = response.get('message', 'Error sending OTP')
                        self.after(0, lambda: print(f"Failed to resend OTP: {error_message}"))
                else:
                    self.after(0, lambda: print("Invalid response from server"))

            except Exception as e:
                self.after(0, lambda: print(f"An error occurred: {str(e)}"))

            self.after(0, self.start_timer)  # Restart the timer after the OTP is sent

        # Run the API call in a separate thread to prevent UI freezing
        thread = threading.Thread(target=task)
        thread.start()

    def get(self):
        return self.entry.get()
