import random
import string
import webbrowser
from tkinter import Tk, Label, Entry, Button, messagebox

# Dictionary to store shortened URLs
url_mapping = {}

def generate_short_url():
    characters = string.ascii_letters + string.digits
    return ''.join(random.choice(characters) for _ in range(6))

def shorten_url():
    long_url = entry_long.get().strip()
    if not long_url:
        messagebox.showerror("Error", "Please enter a URL")
        return

    short_code = generate_short_url()
    while short_code in url_mapping:
        short_code = generate_short_url()

    url_mapping[short_code] = long_url
    entry_short.delete(0, "end")
    entry_short.insert(0, f"http://short.url/{short_code}")

def open_short_url():
    short_url = entry_short.get().strip()
    if short_url.startswith("http://short.url/"):
        short_code = short_url.split("/")[-1]
        if short_code in url_mapping:
            webbrowser.open(url_mapping[short_code])
        else:
            messagebox.showerror("Error", "Short URL not found")
    else:
        messagebox.showerror("Error", "Invalid short URL format")

# GUI
root = Tk()
root.title("URL Shortener")

Label(root, text="Enter Long URL:").grid(row=0, column=0, padx=10, pady=5)
entry_long = Entry(root, width=40)
entry_long.grid(row=0, column=1, padx=10, pady=5)

Button(root, text="Shorten", command=shorten_url).grid(row=1, column=0, columnspan=2, pady=5)

Label(root, text="Short URL:").grid(row=2, column=0, padx=10, pady=5)
entry_short = Entry(root, width=40)
entry_short.grid(row=2, column=1, padx=10, pady=5)

Button(root, text="Open URL", command=open_short_url).grid(row=3, column=0, columnspan=2, pady=5)

root.mainloop()
