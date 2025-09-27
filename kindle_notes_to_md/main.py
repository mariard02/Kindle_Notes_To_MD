import tkinter as tk
from tkinter import messagebox
from . import kindle_notes as kn
import os
import warnings

warnings.filterwarnings("ignore", category=UserWarning, module='tkinter')

class KindleApp:
    def __init__(self, root):
        self.root = root
        self.root.title("📚 Kindle Notes to Markdown")
        self.root.geometry("600x300")

        self.file_path = "/Volumes/NO NAME/documents/My Clippings.txt"
        self.book_list = []
        self.filtered_books = []
        self.selected_book = tk.StringVar()
        self.md_content = ""

        self.search_btn = tk.Button(root, text="Search Clippings file", command=self.search_file)
        self.search_btn.pack(pady=10)

        self.filter_label = tk.Label(root, text="Filter books:")
        self.filter_entry = tk.Entry(root)
        self.filter_entry.bind("<KeyRelease>", self.update_listbox)
        self.filter_label.pack_forget()
        self.filter_entry.pack_forget()

        self.listbox = tk.Listbox(root, height=6)
        self.listbox.bind("<<ListboxSelect>>", self.on_book_select)
        self.listbox.pack_forget()

        self.generate_btn = tk.Button(root, text="Generate Markdown", command=self.generate_markdown)
        self.generate_btn.pack(pady=10)

        self.save_btn = tk.Button(root, text="Select folder to save file", command=self.save_file)
        self.save_btn.pack(pady=10)

    def search_file(self):
        if not os.path.exists(self.file_path):
            messagebox.showerror("Error", f"File not found: {self.file_path}")
            return

        notes = kn.Notes(self.file_path)
        self.book_list = sorted(list(notes.ExtractBookList()))
        if not self.book_list:
            messagebox.showwarning("Warning", "No books found in the Clippings file")
            return
        self.filtered_books = self.book_list.copy()

        self.filter_label.pack(pady=5)
        self.filter_entry.pack(pady=5)
        self.listbox.pack(pady=5, fill=tk.X)
        self.update_listbox()

        messagebox.showinfo("File found", f"File found at {self.file_path}")

    def update_listbox(self, event=None):
        search_text = self.filter_entry.get().lower()
        self.filtered_books = [b for b in self.book_list if search_text in b.lower()]
        self.listbox.delete(0, tk.END)
        for book in self.filtered_books:
            self.listbox.insert(tk.END, book)

    def on_book_select(self, event):
        if self.listbox.curselection():
            index = self.listbox.curselection()[0]
            self.selected_book.set(self.filtered_books[index])

    def generate_markdown(self):
        book = self.selected_book.get()
        if not book:
            messagebox.showwarning("Warning", "No book selected")
            return
        libro = kn.Book(self.file_path, book)
        self.md_content = kn.format_annotations(libro)
        messagebox.showinfo("Success", f"Markdown generated for '{book}' ✅")

    def save_file(self):
        if not self.md_content:
            messagebox.showwarning("Warning", "No Markdown content generated yet")
            return
        import tkinter.filedialog as fd
        folder = fd.askdirectory(title="Select folder to save file")
        if not folder:
            messagebox.showwarning("Warning", "No folder selected")
            return
        save_path = os.path.join(folder, f"{self.selected_book.get()}.md")
        with open(save_path, "w", encoding="utf-8") as f:
            f.write(self.md_content)
        messagebox.showinfo("Saved", f"File saved at: {save_path}")

def run_app():
    root = tk.Tk()
    app = KindleApp(root)
    root.mainloop()

if __name__ == "__main__":
    run_app()