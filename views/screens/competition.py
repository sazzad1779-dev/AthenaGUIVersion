import customtkinter as ctk
from controllers.competition_controller import get_comp
from dotenv import load_dotenv, dotenv_values
import os
import threading
from controllers.log_controller import post
from utils.helpers import get_path
load_dotenv()

class CompetitionFrame(ctk.CTkFrame):

    def __init__(self, master, switch_content=None, controller=None):
        super().__init__(master)
        self.controller = controller
        self.switch_content = switch_content
        self.completion_label = ctk.CTkLabel(self, text="Competition Section", font=("Arial", 20, "bold"))
        self.completion_label.pack(pady=10)

        # Scrollable frame for dynamic list
        self.scrollable_frame = ctk.CTkScrollableFrame(self)
        self.scrollable_frame.pack(expand=True, fill="both", padx=10, pady=(5, 10))

        self.add_competitions()

    def add_competitions(self):
        # Create and start a thread for fetching competitions
        fetch_thread = threading.Thread(target=self.fetch_competitions_data)
        fetch_thread.start()

    def fetch_competitions_data(self):
        # Fetch competition data in a separate thread
        env_vars = dotenv_values(get_path(".env"))
        api_key = env_vars.get('API_KEY')

        ow, cw = get_comp(api_key)

        # Prepare the competition data dictionary
        competitions = {
            # "Daily Competition": self.formet_data_maker(ds),
            "Competition": self.formet_data_maker(ow),
            "Participated Competition": self.formet_data_maker(cw),
            # "Monthly Competition": self.formet_data_maker(ms)
        }

        # Once data is fetched, update the UI on the main thread
        self.display_competitions(competitions)

    def display_competitions(self, competitions):
        # This method updates the UI with competition data
        for category, comps in competitions.items():
            # Add category label
            category_label = ctk.CTkLabel(self.scrollable_frame, text=category, font=("Arial", 16, "bold"), anchor="w")
            category_label.pack(anchor="w", fill="x", padx=10, pady=(10, 0))

            if comps:
                for comp in comps:
                    # Competition frame to hold details
                    comp_frame = ctk.CTkFrame(self.scrollable_frame, fg_color=("#f5f5f7", "#2d313c"), corner_radius=10)
                    comp_frame.pack(fill="x", padx=10, pady=5)

                    # Top row: competition details (ID on the left, status on the right)
                    top_row_frame = ctk.CTkFrame(comp_frame, fg_color="transparent")
                    top_row_frame.pack(fill="x", padx=10, pady=5)

                    # Competition ID
                    comp_id_label = ctk.CTkLabel(top_row_frame, text=f"Competition {comp['competitionId']}",
                                                 font=("Arial", 14, "bold"), anchor="w")
                    comp_id_label.pack(side="left", padx=10)

                    # Status label
                    txt_color = ''
                    if comp['status'] == "ongoing":
                        txt_color = ["#0dce27", "#0dce27"]
                    elif comp['status'] == "completed":
                        txt_color = ["#e34a4a", "#e34a4a"]
                    elif comp['status'] == "upcoming":
                        txt_color = ["#f2de18", "#f2de18"]
                    if comp["status"]=="ongoing":
                        time_map = "Remaining Time"
                    elif comp["status"] == "completed":
                        time_map = "Competition"
                    else:
                        time_map = "Start in "

                    status_label = ctk.CTkLabel(top_row_frame, text=f"{comp['status']}",
                                                font=("Arial", 14,"bold"), anchor="e", text_color=txt_color)
                    status_label.pack(side="right", padx=5)
                    if category=="Competition":
                        participate_label = ctk.CTkLabel(top_row_frame, text=f"participated: {comp['participants']}",
                                                    font=("Arial", 14,"bold"), anchor="e", text_color=["#000000", "#ffffff"])
                        participate_label.pack(side="right", padx=30)

                    remaintime_label = ctk.CTkLabel(top_row_frame, text=f"{time_map} {comp['remainingTime']}",
                                                font=("Arial", 14,"bold"), anchor="e", text_color=["#000000", "#ffffff"])
                    remaintime_label.pack(side="left", padx=20)


                    # Bottom row: timeline and buttonss
                    bottom_row_frame = ctk.CTkFrame(comp_frame, fg_color="transparent")
                    bottom_row_frame.pack(fill="x", padx=10, pady=5)

                    # Timeline label
                    timeline_label = ctk.CTkLabel(bottom_row_frame, text=f"Timeline: {comp['timeline']}",
                                                  font=("Arial", 12))
                    timeline_label.pack(side="left", padx=10)
                    # Buttons for Conditions and Participate
                    participate_button = ctk.CTkButton(bottom_row_frame, text="Participate Now", fg_color="transparent", command=lambda comp_id=comp['competitionId']: self.participate_action(comp_id))
                    participate_button.pack(side="right", padx=1)
                    if category=="Competition" and  comp['status'] == "ongoing":
                        participate_button.configure(state="normal")
                    else:
                        participate_button.configure(state="disabled")

                    conditions_button = ctk.CTkButton(bottom_row_frame, text="Terms", text_color=["#3d3838", "#e6e6e6"],
                                                      fg_color="transparent", hover_color=None, command=self.conditions_action)
                    conditions_button.pack(side="right", padx=1)

                    overview_button = ctk.CTkButton(bottom_row_frame, text="Overview", text_color=["#3d3838", "#e6e6e6"],
                                                    fg_color="transparent", hover_color=None, command=self.overview_action)
                    overview_button.pack(side="right", padx=1)

            else:
                # Show "No competition running" message if empty
                no_comp_label = ctk.CTkLabel(self.scrollable_frame, text="Competition Doesn't Exist.", font=("Arial", 12, "italic"))
                no_comp_label.pack(anchor="w", fill="x", padx=10, pady=5)

    def post_log_data(self):
        post(self.data)

    def participate_action(self, comp_id):

        
        self.controller.competition_id = comp_id[1:]
        self.data = {
        "competitionId": self.controller.competition_id,
        "systemType":"windows",
        "activityType": "competition",
        "activityData": "Successfully, User participated in the Competition"
        }
        fetch_thread = threading.Thread(target=self.post_log_data)
        fetch_thread.start()

        self.pack_forget()
        self.switch_content("load_dataset") #system_check
        

    def conditions_action(self):
        self.pack_forget()
        self.switch_content("terms")

    def overview_action(self):
        self.pack_forget()
        self.switch_content("overview")

    def formet_data_maker(self, data):
        if data is None:
            return []
        for i in range(len(data)):
            data[i]["competitionId"] ='#' + data[i]['competitionId']
            data[i]["timeline"]= data[i]['startDate'].split('T')[0] + ' to ' + data[i]['endDate'].split('T')[0]
            try:
                if data[i]['participants']:
                    data[i]['participants'] =data[i]['participants']
            except:
                data[i]['participants'] = 0
        return data


