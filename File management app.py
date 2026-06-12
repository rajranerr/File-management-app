# import the file
import os
import shutil
from tkinter import Tk, Label, Button, Listbox, filedialog, messagebox, END

class FileManagerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Python file Manager")
        self.root.geometry("500x400")
        self.current_dir = os.getcwd()

        # UI Elements
        self.label = Label(root, text=f"Path: {self.current_dir}", wraplength=450, fg="blue")
        self.label.pack(pady=5)

        self.listbox = Listbox(root, width=60, height=15)
        self.listbox.pack(pady=5)
        self.listbox.bind('<Double-Button-1>', self.on_double_click)

        # Buttons
        Button(root, text="Opene Folder", command=self.browse_folder).pack(side="left", padx=20)
        Button(root, text="Delete selected", command=self.delete_file, fg="red").pack(side="right", padx=20)

        self.populate_list()

    def populate_list(self):
        """Clears and re-populates the list with files and directories."""
        self.listbox.delete(0, END)
        self.label.config(text=f"Path: {self.current_dir}")
        try:
            # Add option to go up a directory
            self.listbox.insert(END, ".. (Go Up)")
            for item in os.listdir(self.current_dir):
                self.listbox.insert(END, item)
        except Exception as e:
            messagebox.showerror("Error", f"Could not read directory: {e}")

    def browse_folder(self):
        """Select a new root folder."""
        selected = filedialog.askdirectory(initialdir=self.current_dir)
        if selected:
            self.current_dir = selected
            self.populate_list()

    def on_double_click(self, event):
        """Navigate into double-clicked folders."""
        selected_item = self.listbox.get(self.listbox.curselection())
        if selected_item == ".. (Go Up)":
            self.current_dir = os.path.dirname(self.current_dir)
            self.populate_list()
            return
        
        potential_path = os.path.join(self.current_dir, selected_item)
        if os.path.isdir(potential_path):
            self.current_dir = potential_path
            self.populate_list()

    def delete_file(self):
        """Delete the highlighted item from the disk."""
        try:
            selected_item = self.listbox.get(self.listbox.curselection())
            if selected_item == ".. (Go Up)":
                return
            
            targer_path = os.path.join(self.current_dir, selected_item)
            confirm = messagebox.askyesno("Confirm", f"Are you sure you want to delete {selected_item}?")

            if confirm:
                if os.path.isdir(targer_path):
                    shutil.rmtree(targer_path)
                else:
                    os.remove(targer_path)
                self.populate_list()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to delete: {e}")

if __name__ == "__main__":
    root = Tk()
    app = FileManagerGUI(root)
    root.mainloop()