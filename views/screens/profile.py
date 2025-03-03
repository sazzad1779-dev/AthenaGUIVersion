import customtkinter as ctk
from utils.helpers import load_icon_ld

class ProfileFrame(ctk.CTkFrame):

    def __init__(self, master, switch_content, controller):
        super().__init__(master)
        self.controller = controller
        self.build_profile_ui()

    def build_profile_ui(self):
        self.load_profile_info()

    def load_profile_info(self):
        try:
            # Loading profile image using ICONS dictionary and load_icon_ld function
            profile_photo = load_icon_ld("profile_image", Image_size=150, ctkImage_size=150, profile=True)
        except Exception as e:
            print(f"Error loading profile image: {e}")
            profile_photo = None  # Set to None in case of error

        # Left Frame for profile image
        left_frame = ctk.CTkFrame(self, corner_radius=10)
        left_frame.grid(row=0, column=0, padx=20, pady=20, sticky="n")

        if profile_photo:
            # Displaying the profile image if loaded successfully
            profile_image_label = ctk.CTkLabel(left_frame, text=None, image=profile_photo)
            profile_image_label.pack(padx=20, pady=20)

            # Bind the label to allow image selection on click
            profile_image_label.bind("<Button-1>", lambda event: self.select_new_image(profile_image_label))

        # Right Frame for profile information
        right_frame = ctk.CTkFrame(self, corner_radius=10, fg_color="transparent")
        right_frame.grid(row=0, column=1, padx=20, pady=20, sticky="n")

        # Profile Information Label
        profile_label = ctk.CTkLabel(right_frame, text="Profile Information", font=("Arial", 16, "bold"))
        profile_label.grid(row=0, column=0, padx=10, pady=10, sticky="w")
        self.controller.set_user_info()
        # Fetching current user info from the controller
        current_info = self.controller.get_user_info()

        # Dictionary to store the labels for each field
        self.labels = {}

        # Looping through the user info and displaying the key-value pairs
        for idx, (key, value) in enumerate(current_info.items()):
            field_label = ctk.CTkLabel(right_frame, text=f"{key}: ", font=("Arial", 14, "bold"), anchor="w")
            field_label.grid(row=idx + 1, column=0, sticky="w", padx=10, pady=5)

            value_label = ctk.CTkLabel(right_frame, text=value, font=("Arial", 14), anchor="w")
            value_label.grid(row=idx + 1, column=1, sticky="w", padx=10, pady=5)
            self.labels[key] = value_label  # Storing value labels for potential future updates


    def select_new_image(self, profile_image_label):
        # Placeholder for selecting new image functionality
        print("Select new image functionality goes here.")

    def edit_profile_info(self, current_info):
        # Placeholder for editing profile information
        print("Edit profile info functionality goes here.")
