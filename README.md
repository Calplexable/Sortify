🧭 Sortify – Smart File Sorter

“Automatically organize your messy folders by file type or date — in one click.”

📝 Overview

Sortify is a lightweight desktop tool built with Python that helps you instantly organize cluttered folders.
It automatically sorts your files into subfolders based on file type (e.g., .jpg, .pdf, .docx) or last modified date.

You can use it as a command-line tool (free version) or a Pro GUI version with a clean interface, drag & drop, and undo support.

⚙️ Features

✅ Sort files by type or date
✅ Undo last sort to revert mistakes
✅ Preview mode before confirming
✅ Lightweight — no installation required
✅ Works on Windows, macOS, and Linux

📦 Installation
Option 1 – Run the Python script

Clone this repository:

git clone https://github.com/Calplexable/sortify.git
cd sortify

Install requirements:

pip install -r requirements.txt

Run:

python src/sorter.py

Option 2 – Download Sortify GUI (Recommended)

Download the ready-to-use .exe file from Gumroad (Pro Version):
👉 Download Sortify Pro

🖥️ Usage Examples
CLI Version

# Sort by file type

python src/sorter.py --mode type --path "C:\Users\YourName\Downloads"

# Sort by date

python src/sorter.py --mode date --path "C:\Users\YourName\Downloads"

GUI Version

Launch Sortify.exe

Choose a folder

Select sort mode (Type or Date)

Click Sort Now!

Relax and watch your folder get organized 😎

🧩 Technologies Used

Python 3.10+

tkinter / customtkinter – for GUI

os, shutil, pathlib – for file operations

pyinstaller – to package as executable

🧠 Future Plans

Add “Smart Rules” (custom filters like image vs document vs media)

Cloud backup option

Folder monitoring (auto-sort on file changes)

🧑‍💻 Author

Created by: Callum Gunn
Portfolio: COMING SOON
GitHub: https://github.com/Calplexable
Twitter: https://x.com/CalG1218
LinkedIn: https://www.linkedin.com/in/callum-gunn-076653385/

💰 Support the Project

If you find Sortify useful, you can:
☕ Buy me a coffee

💾 Get Sortify Pro on Gumroad

⭐ Star this repo on GitHub to support development

📸 Screenshots (add these later)

Before/after comparison of a messy folder

Sortify GUI main screen

Sorting progress

⚖️ License

MIT License — free for personal and commercial use.
Feel free to modify, but please credit the original author.
