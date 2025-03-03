import customtkinter as ctk

class Toast:
    def __init__(self, parent, message, message_type="info", width=300, height=50, duration=3000):
        self.parent = parent
        self.message = message
        self.duration = duration
        self.message_type = message_type
        self.toast_width = width
        self.toast_height = height
        self.x_pos = self.parent.winfo_width()  # Start off-screen to the right
        self.y_pos = 20  # Fixed y position for the toast (top-right corner)

        # Create the toast label but pass width and height to the constructor
        self.toast = ctk.CTkLabel(self.parent, text=self.message, 
                                  fg_color=self.get_bg_color(), 
                                  text_color=self.get_text_color(), 
                                  font=("Arial", 14, "bold"),
                                  width=self.toast_width, height=self.toast_height)
        
        # Initialize the animation
        self.animate_toast()

    def get_bg_color(self):
        # Define background color based on message type
        if self.message_type == "success":
            return "#4CAF50"  # Green for success
        elif self.message_type == "error":
            return "#f44336"  # Red for error
        elif self.message_type == "warning":
            return "#FFC107"  # Yellow for warning
        else:  # Default to info
            return "#2196F3"  # Blue for info

    def get_text_color(self):
        # Define text color based on message type
        if self.message_type == "warning":
            return "black"  # Black text for warning
        else:
            return "white"  # White text for other message types

    def animate_toast(self):
        # Animate the toast to slide in from the right
        self.toast.place(x=self.x_pos, y=self.y_pos)
        
        if self.x_pos > (self.parent.winfo_width() - self.toast_width - 20):
            self.x_pos -= 20  # Move the toast to the left in steps
            self.parent.after(10, self.animate_toast)  # Repeat animation every 10 milliseconds
        else:
            # After animation, keep the toast visible for the duration and then hide it
            self.parent.after(self.duration, self.hide_toast)

    def hide_toast(self):
        # Animate the toast to slide out and then destroy it
        if self.x_pos < self.parent.winfo_width():
            self.x_pos += 20  # Slide the toast out to the right
            self.toast.place(x=self.x_pos, y=self.y_pos)
            self.parent.after(10, self.hide_toast)
        else:
            self.toast.destroy()  # Remove the toast from the screen after sliding out
