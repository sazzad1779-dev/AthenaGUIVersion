
import customtkinter as ctk
import threading
from controllers.handle_api_request import handle_post_request
class NotificationUpdater(ctk.CTkFrame):
    """NotificationUpdater for handling background notification updates."""

    def __init__(self, master,frame,  profile_label):
        super().__init__(master)
        self.profile_label = profile_label
        self.frame = frame
        self.canvas = None
        self.stop_event = threading.Event()
        self.start_notification_thread()

    def fetch_notifications(self):
        """Function to fetch notifications from the API using the handle_post_request function."""
        response = handle_post_request("NOTIFICATION_API_URL")
        if response["status"] == "success" and "data" in response["data"]:
            return response["data"]["data"]  # Return the list of notifications
        else:
            print(f"Error fetching notifications: {response.get('message', 'Unknown error')}")
        return []
    def fetch_unread_count(self, callback):
        """Fetch unread notifications and pass the result to the callback function."""
        
        try:
            notifications = self.fetch_notifications()  # Reuse the fetch_notifications function
            unread_count = sum(1 for notification in notifications if not notification["isRead"])
            callback(unread_count)  # Pass the unread count back to the callback
        except Exception as e:
            print(f"Error fetching notifications: {e}")

    def notification_point(self, notification_num):
        """Update the notification point UI."""
        font = 8
        # When there are notifications
        if notification_num and int(notification_num) > 0:
            if int(notification_num) > 9:
                notification_num = "9+"
                font = 7

            # Create canvas if it doesn't exist
            if not self.canvas:
                self.canvas = ctk.CTkCanvas(self.frame, width=16, height=16, bg="#000000", highlightthickness=0)
                self.canvas.place(x=self.profile_label.winfo_x() + 20, y=self.profile_label.winfo_y())

            # If the canvas exists, clear it before redrawing
            if self.canvas.winfo_exists():
                self.canvas.delete("all")

            # Draw a circle on the canvas (this will be the background of the number label)
            self.canvas.create_oval(0, 0, 16, 16, fill="#0d4bf1")

            # Add the number text inside the circle
            self.canvas.create_text(8 + (2 if font == 7 else 0), 8, text=notification_num, fill="white", font=("Arial", font, "bold"))

        # When there are no notifications and the canvas exists, destroy it
        elif self.canvas and self.canvas.winfo_exists():
            self.canvas.destroy()  # Destroy the canvas completely
            self.canvas = None

    def fetch_notifications_in_background(self):
        """Background thread that fetches notifications and updates the UI every 600 seconds."""
        interval = 6  # Fetch every 600 seconds (10 minutes)
        while not self.stop_event.is_set():  # Continue until stop_event is set
            try:
                # Fetch unread notifications
                self.fetch_unread_count(callback=lambda count: self.master.after(0, self.update_ui, count))
                # Sleep for 600 seconds before fetching again or exit if stop_event is set
                self.stop_event.wait(interval)
            except Exception as e:
                print(f"Error in background notification fetch: {e}")

    def update_ui(self, notification_num):
        """Update the UI in the main thread."""
        self.notification_point(notification_num)

    def start_notification_thread(self):
        """Start a single background thread for fetching notifications."""
        thread = threading.Thread(target=self.fetch_notifications_in_background, daemon=True)
        thread.start()

    def stop_notification_thread(self):
        """Stop the notification thread gracefully."""
        self.stop_event.set()

