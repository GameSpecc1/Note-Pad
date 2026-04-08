import tkinter as tk
from tkinter import filedialog

# Create main window
root = tk.Tk()
root.title("Simple Notepad")
root.geometry("600x400")

# Create text area
text_area = tk.Text(root, wrap="word")
text_area.pack(expand=True, fill="both")

# --- Status Bar ---
status_bar = tk.Label(root, text="Ready", anchor="w")
status_bar.pack(fill="x", side="bottom")

# --- Functions ---

def update_status(event=None):
    text = text_area.get(1.0, tk.END)

    # Word count
    words = len(text.split())

    # Character count (without last newline)
    chars = len(text) - 1

    # Cursor position
    cursor_position = text_area.index(tk.INSERT)
    line, column = cursor_position.split(".")

    status_bar.config(
        text=f"Words: {words}   Characters: {chars}   Line: {line} Column: {int(column)+1}"
    )

def new_file():
    text_area.delete(1.0, tk.END)
    update_status()

def open_file():
    file_path = filedialog.askopenfilename(
        filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
    )
    if file_path:
        with open(file_path, "r") as file:
            text_area.delete(1.0, tk.END)
            text_area.insert(tk.END, file.read())
        update_status()

def save_file():
    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
    )
    if file_path:
        with open(file_path, "w") as file:
            file.write(text_area.get(1.0, tk.END))

# --- Menu ---
menu = tk.Menu(root)
root.config(menu=menu)

file_menu = tk.Menu(menu, tearoff=False)
menu.add_cascade(label="File", menu=file_menu)
file_menu.add_command(label="New", command=new_file)
file_menu.add_command(label="Open", command=open_file)
file_menu.add_command(label="Save", command=save_file)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=root.quit)

# Update status when typing or clicking
text_area.bind("<KeyRelease>", update_status)
text_area.bind("<ButtonRelease>", update_status)

# Run app
root.mainloop()