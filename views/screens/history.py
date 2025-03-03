import customtkinter as ctk
from tkinter import ttk
from controllers.history_contorller import get_history_data

class HistoryFrame(ctk.CTkFrame):

    def __init__(self, master, switch_content, controller):
        super().__init__(master)
        self.controller = controller

        self.History_label = ctk.CTkLabel(self, text="History Section", font=("Arial", 20, "bold"))
        self.History_label.pack(pady=20)

        self.show_table()

    def show_table(self):
        # Apply the style to the Treeview widget
        style = ttk.Style()
        style.theme_use("default")

        # Modify the text size for the rows
        style.configure("Treeview",
                        background="#2a2d2e",
                        foreground="white",
                        rowheight=25,
                        relief="relif",
                        fieldbackground="#343638",
                        bordercolor="#fffdfd",
                        font=("Arial", 12))  # Set the font and size for the row content

        # Modify the text size for the heading
        style.configure("Treeview.Heading",
                        background="#0e1015",
                        foreground="#afafaf",
                        relief="solid",
                        borderwidth=2,
                        bordercolor="#fffdfd",
                        font=("Arial", 15, "bold"))  # Set the font and size for the headings

        # Making the background transparent
        style.configure("Treeview", background="#1E212A", fieldbackground="transparent", rowheight=35)
        style.map("Treeview", background=[('selected', '#161920')])
        style.map("Treeview.Heading",
          background=[('active', '#000000')])  # Change to your desired active color

        # Create a Treeview widget
        columns = ("Competition ID", "Start Date", "End Date", "Competition Type", "Experiment Date", "Dataset Name", "Accuracy Score", "Benchmark")
        tree = ttk.Treeview(self, columns=columns, show="headings", height=6,)

        # Define column headers
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, anchor="center", width=120)  # Set column width and alignment

        data = get_history_data()

        if data:
            # Insert the example data into the Treeview
            for row in data:
                tree.insert("", "end", values=row)

        # Pack the Treeview into the frame
        tree.pack(padx=20, pady=10, expand=True, fill="both")
