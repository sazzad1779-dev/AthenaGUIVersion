import customtkinter as ctk
import os
from pathlib import Path
from pathlib import Path
# import pandas as pd
# from docx import Document
from collections import defaultdict
class PreprocessingFrame(ctk.CTkFrame):
    """Preprocessing content that goes into main_area."""

    def __init__(self, master, switch_content, controller):
        super().__init__(master)
        self.switch_content = switch_content
        self.controller = controller
        self.file_path = None
        self.file_info_list = []
        # Grid Configuration
        self.grid_columnconfigure(0, weight=1)  # Ensure everything aligns properly
        self.grid_columnconfigure(1, weight=1)  # Ensure buttons are centered

        # Title Label at the left side, in the first row
        self.title_label = ctk.CTkLabel(self, text="Process The Dataset", font=("Arial", 20, "bold"))
        self.title_label.grid(row=0, column=0, columnspan=2, padx=20, pady=10,)  # Stick to left (west)

        # Frame for holding dataset and device information, in the second row
        info_frame = ctk.CTkFrame(self, fg_color="transparent")
        info_frame.grid(row=1, column=0, columnspan=2, padx=20, pady=10, sticky="ew")  # Spans across entire row

        # Dataset Information
        dataset_info_label = ctk.CTkLabel(info_frame, text="Data Information", font=("Arial", 16, "bold"))
        dataset_info_label.grid(row=0, column=0, columnspan=2, sticky="w", padx=10, pady=(10, 5))  # Left aligned
        # Get all files with allowed extensions

        # Example data information
        data_info = self.get_dataset_summary(self.controller.file_path)
        
        row_num = 1
        for key, value in data_info.items():
            key_label = ctk.CTkLabel(info_frame, text=f"{key}:", font=("Arial", 14))
            value_label = ctk.CTkLabel(info_frame, text=f"{value}", font=("Arial", 14))
            key_label.grid(row=row_num, column=0, padx=40, pady=2, sticky="w")
            value_label.grid(row=row_num, column=1, padx=40, pady=2, sticky="w")
            row_num += 1

        # Back Button
        self.btn_Back = ctk.CTkButton(
            self,
            text="Back",
            font=("Calibri", 18, "bold"),
            command=self.back_action,
            width=150,
            height=50
        )
        self.btn_Back.grid(sticky="e", row=2, column=0, padx=(0, 10), pady=20)  # Aligned right within column 0
        if len(self.file_info_list)>0:
            # Start Pre-processing Button at the bottom
            self.btn_Start = ctk.CTkButton(
                self,
                text="Start Processing",
                font=("Calibri", 18, "bold"),
                command=self.start_preprocessing,
                width=150,
                height=50
            )
            self.btn_Start.grid(sticky="w", row=2, column=1, padx=(10, 0), pady=20)  # Aligned left within column 1
        else:
            dataset_info_label = ctk.CTkLabel(info_frame, text="No file for Preprocessing. Please select dataset directory", font=("Arial", 16, "bold"),text_color="#d97c61")
            dataset_info_label.grid(row=8, column=1, columnspan=1, sticky="w", padx=10, pady=(10, 5))  # Left aligned

    def start_preprocessing(self):
        """Placeholder method for starting preprocessing."""
        self.pack_forget()
        self.switch_content("preprocessing_progress")
    def back_action(self):
        self.pack_forget()
        self.switch_content("load_dataset")


    def get_files_by_extension(self,directory, extensions=("txt", "xlsx", "xls", "csv", "docx")):
        """
        Get a list of file paths in the given directory that match the specified extensions.
        
        :param directory: The directory path where files are searched.
        :param extensions: A tuple of allowed file extensions (default: .txt, .xlsx, .xls, .csv, .docx).
        :return: A list of file paths matching the specified extensions.
        """
        directory_path = Path(directory)
        
        if not directory_path.exists() or not directory_path.is_dir():
            raise ValueError("Invalid directory path provided.")

        return [str(file) for file in directory_path.glob("*") if file.suffix[1:] in extensions]


  

    def get_dataset_summary(self,directory, extensions=("txt", "xlsx", "xls", "csv", "docx")):
        """
        Generate a dataset summary from the given directory.

        :param directory: The directory containing the dataset files.
        :param extensions: Tuple of allowed file extensions.
        :return: Dictionary containing dataset summary.
        """
        files = self.get_files_by_extension(directory, extensions)

        
        file_count_by_extension = defaultdict(int)
        total_size_bytes = 0
        largest_file = None
        smallest_file = None

        for file in files:
            file_info = self.get_file_details(file)
            if file_info:
                self.file_info_list.append(file_info)
                file_count_by_extension[file_info["file_extension"]] += 1
                total_size_bytes += file_info["file_size_mb"] * (1024 ** 2)  # Convert MB back to bytes

                # Track largest and smallest files
                if largest_file is None or file_info["file_size_mb"] > largest_file["size"]:
                    largest_file = {"name": file_info["file_name"], "size": file_info["file_size_mb"]}
                if smallest_file is None or file_info["file_size_mb"] < smallest_file["size"]:
                    smallest_file = {"name": file_info["file_name"], "size": file_info["file_size_mb"]}

        total_size_mb = total_size_bytes / (1024 ** 2)
        avg_file_size_mb = total_size_mb / len(self.file_info_list) if self.file_info_list else 0
        
        
        
        return {
            "Directory Name": self.controller.file_path,
            "total_files": len(self.file_info_list),
            "total_size_mb": round(total_size_mb, 2) if total_size_bytes > 0 else 0.0,
            "average_file_size_mb": round(avg_file_size_mb, 2) if self.file_info_list else 0.0,
            "file_counts_by_extension": dict(file_count_by_extension) if file_count_by_extension else "No files found",
            "largest_file": (
                f"[Name: {largest_file['name']}, Size: {largest_file['size']} MB]"
                if largest_file else "No files found"
            ),
            "smallest_file": (
                f"[Name: {smallest_file['name']}, Size: {smallest_file['size']} MB]"
                if smallest_file else "No files found"
            ),
        }


    def get_file_details(self,file_path):
        """
        Get detailed information about a single file.

        :param file_path: Path to the file.
        :return: Dictionary containing file details.
        """
        file = Path(file_path)
        
        if not file.exists():
            return None

        file_size_bytes = os.path.getsize(file)
        file_size_mb = file_size_bytes / (1024 ** 2)  # Convert bytes to MB

        file_info = {
            "directory_name": file.name,
            "file_name": file.name,
            "file_path": str(file),
            "file_size_mb": round(file_size_mb, 2),
            "file_extension": file.suffix.lower(),
            "created_at": file.stat().st_ctime,
            "modified_at": file.stat().st_mtime,
        }

        return file_info
