import threading
import customtkinter as ctk

root = ctk.CTk()

def bg():
    try:
        print("Starting bg thread...")
        f = ctk.CTkFont(family="Segoe UI", size=11, weight="bold")
        print("Done bg")
    except Exception as e:
        print(f"Error: {e}")

t = threading.Thread(target=bg)
t.start()
t.join() # wait to see if it throws error
root.destroy()
