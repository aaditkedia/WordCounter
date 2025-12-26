import tkinter as tk
from backend import WordCountBackend
from ui import WordCountUI

def main():
    # 1. Initialize the root Tkinter window
    root = tk.Tk()
    
    # 2. Initialize the Backend (Model)
    backend = WordCountBackend()
    
    # 3. Initialize the UI (View), passing root and backend
    app = WordCountUI(root, backend)
    
    # 4. Start the event loop
    root.mainloop()

if __name__ == "__main__":
    main()