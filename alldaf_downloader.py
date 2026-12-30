"""AllDaf Shiur Downloader: download every shiur by one speaker on one mesechta.
Files go to <folder>\\<speaker>\\<mesechta>\\. Needs Python 3 and customtkinter. Run:  python alldaf_downloader.py
"""
import customtkinter as ctk

from alldaf.app import App
from alldaf.net import cleanup_old_exe

if __name__ == "__main__":
    cleanup_old_exe()
    ctk.set_appearance_mode("light")
    root = ctk.CTk()
    App(root)
    root.mainloop()
