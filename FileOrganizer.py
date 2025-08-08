import os
import shutil
from tkinter import Tk, filedialog, messagebox

# File type categories
FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx"],
    "Videos": [".mp4", ".mkv", ".mov", ".avi"],
    "Music": [".mp3", ".wav", ".aac"],
    "Archives": [".zip", ".rar", ".tar", ".gz"],
    "Others": []
}

def organize_files(directory):
    if not os.path.exists(directory):
        messagebox.showerror("Error", "Directory does not exist.")
        return

    for filename in os.listdir(directory):
        file_path = os.path.join(directory, filename)

        if os.path.isfile(file_path):
            moved = False
            for category, extensions in FILE_CATEGORIES.items():
                if filename.lower().endswith(tuple(extensions)):
                    category_path = os.path.join(directory, category)
                    os.makedirs(category_path, exist_ok=True)
                    shutil.move(file_path, os.path.join(category_path, filename))
                    moved = True
                    break

            if not moved:
                other_path = os.path.join(directory, "Others")
                os.makedirs(other_path, exist_ok=True)
                shutil.move(file_path, os.path.join(other_path, filename))

    messagebox.showinfo("Success", "Files organized successfully!")

def select_directory():
    folder_selected = filedialog.askdirectory()
    if folder_selected:
        organize_files(folder_selected)

if __name__ == "__main__":
    root = Tk()
    root.withdraw()
    messagebox.showinfo("File Organizer", "Select a folder to organize")
    select_directory()
