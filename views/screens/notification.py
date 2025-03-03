import customtkinter as ctk
from config import COLORS
import threading
from controllers.handle_api_request import handle_post_request

class NotificationFrame(ctk.CTkFrame):
    """NotificationFrame for loading and displaying notifications."""

    def __init__(self, master, switch_content, controller):
        super().__init__(master)
        self.controller = controller

        # Configure the layout to allow for proper centering and spacing
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)  # The scrollable frame will expand in the remaining space

        # Title Label for Notifications at the top
        title_label = ctk.CTkLabel(self, text="Notifications", font=("Arial", 24, "bold"))
        title_label.grid(row=0, column=0, pady=5, sticky="nsew")

        # Create a scrollable frame for notifications that takes up the rest of the space
        self.scrollable_frame = ctk.CTkScrollableFrame(self, width=800)
        self.scrollable_frame.grid(row=1, column=0, padx=6, pady=2, sticky="nsew")

        # Load and display the notifications asynchronously
        self.load_notifications_async()

    def load_notifications_async(self):
        """Loads notifications asynchronously and displays them."""
        # Fetch notifications in a separate thread to avoid freezing the UI
        thread = threading.Thread(target=self.load_notifications)
        thread.start()

    def load_notifications(self):
        """Loads and displays the notifications."""
        # Fetch notifications from the API
        notifications = self.fetch_notifications()

        # Update the UI in the main thread
        self.after(0, lambda: self.display_notifications(notifications))

    def fetch_notifications(self):
        """Function to fetch notifications from the API using the handle_post_request function."""
        response = handle_post_request("NOTIFICATION_API_URL")
        if response["status"] == "success" and "data" in response["data"]:
            return response["data"]["data"]  # Return the list of notifications
        else:
            print(f"Error fetching notifications: {response.get('message', 'Unknown error')}")
        return []
    
    def update_is_read(self, notification_id):
        """Function to update the isRead status of a notification using the handle_post_request function."""
        data = {"notificationId": notification_id}
        response = handle_post_request("IS_READ_API_URL", data=data)
        return response["status"] == "success"

    def display_notifications(self, notifications):
        """Displays the fetched notifications in the scrollable frame."""
        row_num = 0

        # Clear the previous notifications in the scrollable frame
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()

        # Ensure the scrollable frame takes up the full width of the parent
        self.scrollable_frame.grid_columnconfigure(0, weight=1)  # Allow it to expand fully

        # Loop through each notification and display it
        for idx, notification in enumerate(reversed(notifications)):
            # Check if the notification is read or unread and assign colors accordingly
            if notification["isRead"]:
                bg_color = [COLORS["notification_read"]["light"], COLORS["notification_read"]["dark"]]
            else:
                bg_color = [COLORS["notification_unread"]["light"], COLORS["notification_unread"]["dark"]]
                self.update_is_read(notification["id"])

            # Create a frame for each notification that takes up the full width
            notification_frame = ctk.CTkFrame(self.scrollable_frame, fg_color=bg_color, corner_radius=10)
            notification_frame.grid(row=row_num, column=0, padx=10, pady=5, sticky="ew")

            # Make sure the notification frame expands fully across the width of the scrollable frame
            notification_frame.grid_columnconfigure(0, weight=1)

            # Notification title that spans the entire width
            title_label = ctk.CTkLabel(notification_frame, text=notification["title"], font=("Arial", 16, "bold"), text_color=["#1e212a", "#dee3e4"])
            title_label.grid(row=0, column=0, padx=20, pady=2, sticky="ew")

            # Notification description with a wraplength based on the full frame width
            description_label = ctk.CTkLabel(notification_frame, text=notification["description"], font=("Arial", 12), text_color=["#2d3037", "#a7b9be"], wraplength=self.scrollable_frame.winfo_width() - 40)
            description_label.grid(row=1, column=0, padx=10, pady=2, sticky="nw")

            row_num += 1

            # Bind click event to mark notification as read
            # self.mark_as_read(notification["id"])

    def mark_as_read(self, notification_id):
        """Marks a notification as read and reloads notifications."""

        # Update the notification status as read in the backend
        success = self.update_is_read(notification_id)
        if success:
            # Reload the notifications after marking one as read
            self.load_notifications_async()
