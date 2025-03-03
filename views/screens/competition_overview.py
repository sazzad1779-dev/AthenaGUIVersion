import customtkinter as ctk

 # Example competition data
competition_info = {
    "name": "October Hackathon",
    "timeline": "2nd Oct to 10th Oct",
    "description": "Join the October Hackathon to test your coding skills in solving various problems!",
    "awards": "1st place: $500\n 2nd place: $300\n 3rd place: $100",
    "system_requirements": "Minimum 8GB RAM\n Minimum 20GB disk space\n Minimum 80GB VRAM",
    "status": "Ongoing"
}

class CompetitionOverviewFrame(ctk.CTkFrame):

    def __init__(self, master, switch_content=None, controller=None):
        super().__init__(master)
        self.competition_info = competition_info
        self.switch_content=switch_content

        # Competition Name
        self.name_label = ctk.CTkLabel(self, text=f"Competition: {self.competition_info['name']}", font=("Arial", 20, "bold"))
        self.name_label.pack(pady=10)

        # Timeline
        self.timeline_label = ctk.CTkLabel(self, text=f"Timeline:", font=("Arial", 15))
        self.timeline_label.pack(anchor="w",pady=5,padx =10)
        self.timeline_label = ctk.CTkLabel(self, text=f"{self.competition_info['timeline']}", font=("Arial", 14))
        self.timeline_label.pack(anchor="w",pady=2,padx =30)

        # Description
        self.description_label = ctk.CTkLabel(self, text=f"Description: ", font=("Arial", 15), wraplength=500, justify="left")
        self.description_label.pack(anchor="w",pady=10, padx=10)
        self.description_label = ctk.CTkLabel(self, text=f"{self.competition_info['description']}", font=("Arial", 12), wraplength=500, justify="left")
        self.description_label.pack(anchor="w",pady=0, padx=30)
        # Awards
        self.awards_label = ctk.CTkLabel(self, text=f"Awards: ", font=("Arial", 15))
        self.awards_label.pack(anchor="w",pady=5,padx=10)

        self.awards_label = ctk.CTkLabel(self, text=f"{self.competition_info['awards']}", font=("Arial", 14))
        self.awards_label.pack(anchor="w",pady=5,padx=30)
        
        # Hardware Recuirements
        self.awards_label = ctk.CTkLabel(self, text=f"Hardware: ", font=("Arial", 15))
        self.awards_label.pack(anchor="w",pady=5,padx=10)

        self.awards_label = ctk.CTkLabel(self, text=f" {self.competition_info['system_requirements']}", font=("Arial", 13),anchor="w")
        self.awards_label.pack(anchor="w",fill="both",pady=5,padx=30)

        back_button = ctk.CTkButton(self, text="Back", 
                                                      command=self.back_action)
        back_button.pack(anchor= "center",side="bottom", padx=10,pady=20)
    def back_action(self):
        self.pack_forget()
        self.switch_content("competition")


    def participate(self):
        print(f"Participating in: {self.competition_info['name']}")


