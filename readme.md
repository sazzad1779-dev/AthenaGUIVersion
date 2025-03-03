# Athena 2.0 Client Application

## Overview

The Athena 2.0 Client Application is a robust and feature-rich desktop application built using Python and Tkinter. It is designed to assist in various data processing tasks, including data finetuning, evaluation, and quality assurance. The application boasts a responsive graphical user interface (GUI), comprehensive data visualization capabilities, and the ability to handle JSON-based data inputs seamlessly.



## Features

- **Dynamic Data Visualization:** Utilizes Matplotlib to create pie charts that represent data statistics and quality metrics.
- **Responsive Design:** Adjusts the GUI layout dynamically based on the window size, ensuring usability across different screen sizes and resolutions.
- **JSON Integration:** Easily load and process data from external JSON files, allowing for flexible data management.
- **System Monitoring:** Integrates with system-level libraries to gather and display system information, including CPU, RAM, GPU stats, and more.
- **Error Handling:** Built-in mechanisms to handle missing files, incorrect data formats, and other common issues, ensuring the application remains stable and user-friendly.

## Technologies and Packages

### Core Technologies

- **Python 3.x:** The primary programming language used for developing the application.
- **Tkinter:** A standard GUI library in Python, used for building the graphical user interface of the application.

### Python Packages

- **Pillow (PIL)**
  
  - **Version:** 10.4.0
  - **Purpose:** A Python Imaging Library (PIL) fork, Pillow is used to handle and process images within the application, such as icons and user profile images.
  - **Usage:** Loading, resizing, and displaying images in the Tkinter interface.

- **tkinterdnd2**
  
  - **Version:** 0.3.0
  - **Purpose:** An extension for Tkinter that adds drag-and-drop support, enhancing the application's usability.
  - **Usage:** Facilitates drag-and-drop functionality, allowing users to drag files and folders directly into the application.

- **Matplotlib**
  
  - **Version:** 3.8.0
  - **Purpose:** A comprehensive library for creating static, animated, and interactive visualizations in Python.
  - **Usage:** Generating pie charts that visually represent data statistics and quality metrics within the application.

- **psutil**
  
  - **Version:** 5.9.5
  - **Purpose:** Provides an interface for retrieving information on system utilization (CPU, memory, disks, network, sensors) and system uptime.
  - **Usage:** Collecting and displaying system statistics such as CPU usage, memory usage, and other critical system metrics.

- **GPUtil**
  
  - **Version:** 1.4.0
  - **Purpose:** A Python module that allows for easy access to NVIDIA GPU information, including GPU load, memory usage, and temperature.
  - **Usage:** Monitoring GPU-related data within the system and displaying it within the application.

- **speedtest-cli**
  
  - **Version:** 2.1.3
  - **Purpose:** A command-line interface for testing internet bandwidth using Speedtest.net.
  - **Usage:** Checking and displaying the user's internet speed, including download and upload speeds.

- **tabulate**
  
  - **Version:** 0.9.0
  - **Purpose:** Provides a simple way to create beautiful ASCII tables in Python.
  - **Usage:** Formatting and displaying tabular data in the console during the development and debugging phases.

## Installation

### Prerequisites

Ensure you have Python 3.x installed on your system. You can download it from the official [Python website](https://www.python.org/).

### Step 1: Clone the Repository

```bash
git clone https://github.com/Devolved-AI/Devolved_AI_Athena_2.0_Client_Application.git
cd Devolved_AI_Athena_2.0_Client_Application
```

### Step 2: Install Required Packages

Install the required Python packages using `pip`:

```bash
#windows
pip install -r requirements.txt
# MacOS
pip install -r requirements_for_mac.txt
```

```bash
#Linux
pip3 install -r requirements.txt
```

### Step 3: Run application
```bash
python main.py
```

This command will install all the necessary packages listed in the `requirements.txt` file, ensuring your environment is set up correctly.

### Step 4: Directory Structure

Here’s a brief overview of the project’s directory structure:

```
Athena-2.0-Client-Application/
│
├── views/
│   ├── screens/
│   │   ├── system_checking.py
│   │   └── load_data.py
│   │   ├── preprocessing.py
│   │   └── history.py
│   │   ├── finetune.py
│   │   └── evaluation.py
│   └── ...
├── controller/
│   ├── utils/
│   │   ├── utils.py
|   ├──preprocessing/
│   │   ├── preprocessing_progress.py
|   ├──browserconnection/
│   │   ├── wallet_connect.py
├── utils
├── assets/
│   ├── images/
│   └── icons/
├── README.md
└── requirements.txt
```

- **views/**: Contains the Python scripts that define the application's various views and functionalities.
- **assets/**: Stores static files like images and icons used in the application.
- **requirements.txt**: Lists all the Python packages and their versions required to run the application.
- **README.md**: The documentation file you’re reading now.

## Test Screens

### Running the Screen

To start the Athena 2.0 Client Application, navigate to the project directory and run the following command:

```bash
# Windows
python views/finetune_result/finetune_result.py
```

```bash
#Linux
python3 views/finetune_result/finetune_result.py
```

### Customizing the Application

- **Charts and Visualization:** Modify the `finetune_result.py` script to change how data is visualized, including chart types and data sources.
- **Interface Design:** You can adjust the Tkinter layout and styling within the `finetune_result.py` to fit specific design requirements, making use of Tkinter's grid or pack layouts.

## Troubleshooting

### Common Issues

- **File Not Found Error:** Ensure that the JSON file is located at the specified path and that the file name is correct.
- **JSON Decode Error:** Verify that your JSON file is correctly formatted and contains valid data.

### Debugging

For more detailed error messages, run the script with Python's verbose option:

```bash
#windows
python -v views/finetune_result/finetune_result.py
```

```bash
#linux
python3 -v views/finetune_result/finetune_result.py
```

This will help in identifying any issues with the script execution.

## Contributing

We welcome contributions from the community! Feel free to fork the repository, make your changes, and submit a pull request. Whether it’s fixing bugs, improving the code, or adding new features, your contributions are highly appreciated.

### How to Contribute

1. Fork the repository.
2. Create a new branch for your feature or bug fix.
3. Commit your changes with clear, descriptive messages.
4. Push your branch to your forked repository.
5. Submit a pull request to the main repository.

## License

This project is licensed under the MIT License. For more details, please see the [LICENSE](LICENSE) file.
