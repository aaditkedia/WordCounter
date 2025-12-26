import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
import os

class WordCountUI:
    def __init__(self, root, backend):
        self.root = root
        self.backend = backend
        self.selected_file_path = None

        self.setup_window()
        self.create_widgets()

    def setup_window(self):
        self.root.title("Modular Word Counter")
        self.root.geometry("600x550")

    def create_widgets(self):
        # --- Section 1: File Selection ---
        self.file_frame = tk.LabelFrame(self.root, text="Option 1: Select File (PDF or TXT)", padx=10, pady=10)
        self.file_frame.pack(padx=10, pady=10, fill="x")

        self.btn_browse = tk.Button(self.file_frame, text="Browse File", command=self.browse_file, bg="#e1e1e1")
        self.btn_browse.pack(side="left", padx=5)

        self.lbl_filename = tk.Label(self.file_frame, text="No file selected", fg="gray", anchor="w")
        self.lbl_filename.pack(side="left", padx=5, fill="x", expand=True)

        self.btn_clear = tk.Button(self.file_frame, text="X", command=self.clear_file, fg="red", font=("Arial", 8, "bold"))
        self.btn_clear.pack(side="right", padx=5)

        # --- Section 2: Manual Text ---
        self.text_frame = tk.LabelFrame(self.root, text="Option 2: Paste Text Below", padx=10, pady=10)
        self.text_frame.pack(padx=10, pady=5, fill="both", expand=True)

        self.text_area = scrolledtext.ScrolledText(self.text_frame, height=10, font=("Arial", 10))
        self.text_area.pack(fill="both", expand=True)

        # --- Section 3: Action Button ---
        self.action_frame = tk.Frame(self.root, pady=10)
        self.action_frame.pack(fill="x")

        self.btn_count = tk.Button(self.action_frame, text="CALCULATE WORD COUNT", 
                                   command=self.on_calculate_click, 
                                   bg="#4CAF50", fg="white", font=("Arial", 12, "bold"), pady=5)
        self.btn_count.pack(fill="x", padx=20)

        # --- Section 4: Result Display ---
        self.result_label = tk.Label(self.root, text="Word Count: 0", font=("Arial", 16, "bold"), fg="#333")
        self.result_label.pack(pady=15)

    def browse_file(self):
        filetypes = (('PDF and Text', '*.pdf *.txt'), ('All files', '*.*'))
        filename = filedialog.askopenfilename(title='Open a file', initialdir='/', filetypes=filetypes)
        
        if filename:
            self.selected_file_path = filename
            self.lbl_filename.config(text=os.path.basename(filename), fg="black")
            self.text_area.config(state='disabled', bg="#f0f0f0")

    def clear_file(self):
        self.selected_file_path = None
        self.lbl_filename.config(text="No file selected", fg="gray")
        self.text_area.config(state='normal', bg="white")

    def on_calculate_click(self):
        # Get manual text (regardless of state, but logic prioritizes file if exists)
        manual_text = self.text_area.get("1.0", tk.END)
        
        # Send data to backend to process
        count, error_msg = self.backend.process_input(self.selected_file_path, manual_text)

        if error_msg:
            messagebox.showerror("Error", error_msg)
        else:
            self.result_label.config(text=f"Word Count: {count}")