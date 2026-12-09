# PySentinel-System-Health-Monitor
Python-based system health and storage monitoring project | SkillMe Week 1 Internship


🚀 PySentinel – Smart Storage Monitor
Monitor

💻 Python-Based System Health Monitoring Project

Welcome to PySentinel! 👋

PySentinel is a simple and useful Python application that monitors computer storage and analyses folder information. It generates a system health report and automatically saves the results in a log file.

This project was developed as part of my Week 1 Remote Python Internship at SkillMe.

🎯


This project was developed as part of my Week 1 Remote Python Internship at SkillMe.

---

🎯 Project Objective

The main objective of PySentinel is to monitor disk storage, calculate folder sizes, identify large files and generate a readable system health report using Python.

✨ Features

- 💾 Disk Usage Monitoring – Displays total and free disk space.
- 📂 Folder Size Analysis – Calculates the total size of a selected folder.
- 📊 File Count – Counts the files inside the selected folder.
- 🔍 Largest Files Detection – Identifies the top 5 largest files.
- 📏 Readable File Sizes – Displays sizes in KB, MB and GB.
- ❤️ Storage Health Status – Shows whether storage is healthy or running low.
- 📝 Automatic Logging – Saves timestamped reports in a log file.
- ⚠️ Error Handling – Handles invalid folder paths.

🛠️ Technologies Used

Technology| Purpose
🐍 Python 3| Programming language
📁 os| Folder and file operations
💽 shutil| Disk storage information
🕒 datetime| Date and time
📏 heapq| Finding largest files

⚙️ Requirements

- Python 3.13
- VS Code or any Python-supported editor.
- No external libraries required.

▶️ How to Run

Step 1: Clone the repository.

git clone YOUR_GITHUB_REPOSITORY_URL

Step 2: Open the project folder.

cd PySentinel

Step 3: Run the Python program.

python monitor.py

Step 4: Enter the folder path you want to analyse.

Press Enter to scan the current folder.

📸 Sample Output

=============================================
       PySentinel - Storage Monitor
=============================================

       SYSTEM HEALTH REPORT
---------------------------------------------
Total Disk : 512.00 GB
Free Disk  : 192.00 GB
Folder Size: 2.45 GB
File Count : 125

TOP 5 LARGEST FILES
---------------------------------------------
1. project.zip - 850.00 MB
2. video.mp4   - 520.00 MB
3. notes.pdf   - 300.00 MB

Storage Status: HEALTHY

Report saved successfully!
=============================================

Note: The above is an illustrative output. Actual results depend on the computer and selected folder.

📂 Project Structure

PySentinel/
│
├── monitor.py
├── health_log.txt
└── README.md

- 🐍 "monitor.py" – Main Python source code.
- 📝 "health_log.txt" – Stores system health report history.
- 📖 "README.md" – Project documentation.

📚 What I Learned

Through this project, I improved my understanding of:

- Python functions and loops.
- File and folder handling.
- Disk space calculations.
- Exception handling.
- Working with Python standard libraries.
- Automatic file logging.

🌟 Future Enhancements

- 📈 Graphical storage reports.
- 🔔 Advanced storage notifications.
- 📊 File extension analytics.
- 🖥️ Interactive system monitoring dashboard.

👩‍💻 Author

Amirthavarshini S

🎓 B.Tech – Information Technology

🏢 SkillMe – Remote Python Internship

📌 Week 1 Project

---

⭐ Thank you for visiting PySentinel!

Learning Python, Building Projects, Growing Every Day! 🚀
