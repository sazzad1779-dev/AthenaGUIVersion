import customtkinter as ctk
import threading
from controllers.browser_connection import connection
from dotenv import dotenv_values, load_dotenv
from utils.helpers import get_path
import time

class ConnectWalletFrame(ctk.CTkFrame):
    def __init__(self, master, switch_content, controller, cmp_btn):
        super().__init__(master)
        self.cmp_btn = cmp_btn
        self.controller = controller
        self.switch_content = switch_content
        # Welcome label for the dashboard
        self.wallet_label = ctk.CTkLabel(self, text="Connecting to Argo wallet...", font=("Arial", 24))
        self.wallet_label.pack(pady=20)
        # Start the connection process in a separate thread
        threading.Thread(target=self.connect_wallet, daemon=True).start()

    def connect_wallet(self):
        load_dotenv()
        env_vars = dotenv_values(get_path('.env'))
        ACCOUNT_INFO = env_vars.get('ACCOUNT_INFO')
        try:
            argo_wallet = connection.ArgoWallet_Connect()
            argo_wallet.connect_and_update_account_info()
            # Update the label on successful connection            
            self.after(0, lambda: self.wallet_label.configure(text="Successfully Wallet Connected."))
            self.controller.set_user_wallet()
            self.cmp_btn.configure(state="normal")
            time.sleep(3)
            self.switch_content("dashboard")
            
        except connection.ArgoWalletConnectionError as e:
            error_message = str(e)  # Store the error message
            error_message= error_message.split(":")[1]
            # Update the label if the connection fails
            print(f"{error_message}")
            if ACCOUNT_INFO:
                self.after(0, lambda: self.wallet_label.configure(text="Wallet is not updated.Redirecting to Dashboard..."))
                time.sleep(3)
                self.switch_content("dashboard")
            else:
                self.after(0, lambda: self.wallet_label.configure(text=f"Failed to Connect Wallet. Please Try again"))
