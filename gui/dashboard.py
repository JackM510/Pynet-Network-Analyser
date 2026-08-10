import tkinter as tk

def launch():
    root = tk.Tk()
    root.title("Pynet - Network Analyser")
    root.geometry("400x200")

    # Left‑aligned container
    stats_frame = tk.Frame(root)
    stats_frame.pack(anchor="w", pady=20, padx=20)

    # Download rate
    download_label = tk.Label(stats_frame, text="Download:")
    download_label.pack(anchor="w", pady=10)

    #Uploda rate
    upload_label = tk.Label(stats_frame, text="Upload:")
    upload_label.pack(anchor="w")

    root.mainloop()