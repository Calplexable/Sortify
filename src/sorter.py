import os, shutil
from datetime import datetime
from pathlib import Path

def sort_by_type(folder_path):
    folder = Path(folder_path)
    for file in folder.iterdir():
        if file.is_file():
            ext = file.suffix[1:] or "unknown"
            target = folder / ext.upper()
            target.mkdir(exist_ok=True)
            shutil.move(str(file), target / file.name)
    print("✅ Files sorted by type!")

def sort_by_date(folder_path):
    folder = Path(folder_path)
    for file in folder.iterdir():
        if file.is_file():
            date_folder = datetime.fromtimestamp(file.stat().st_mtime).strftime("%Y-%m")
            target = folder / date_folder
            target.mkdir(exist_ok=True)
            shutil.move(str(file), target / file.name)
    print("✅ Files sorted by date!")
