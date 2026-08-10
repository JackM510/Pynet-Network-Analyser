import tkinter as tk
from core.network import get_network_speed, get_local_ip

def launch():
    root = tk.Tk()
    root.title("Pynet - Network Analyser")
    root.geometry("400x200")

    # Left‑aligned container
    stats_frame = tk.Frame(root)
    stats_frame.pack(anchor="w", pady=20, padx=20)
    # Throughput Heading
    throughput_title = tk.Label(
        stats_frame, 
        text="Current Rates",
        font=("Arial", 10, "bold")
    )
    throughput_title.pack(anchor="w")
    # Download rate
    download_label = tk.Label(stats_frame, text="Download:")
    download_label.pack(anchor="w", pady=4)
    # Upload rate
    upload_label = tk.Label(stats_frame, text="Upload:")
    upload_label.pack(anchor="w", pady=4)

    # Local IP
    ip_label = tk.Label(stats_frame, text="IP Address:")
    ip_label.pack(anchor="w")


    def update_throughput_stats():
        download, upload = get_network_speed()
        download_label.config(text=f"Download: {download:.2f} MB/s")
        upload_label.config(text=f"Upload: {upload:.2f} MB/s")
        root.after(3000, update_throughput_stats)  # refresh every 3 seconds

    def update_network_info():
        local_ip = get_local_ip()
        ip_label.config(text=f"IP Address: {local_ip}")
        root.after(10000, update_network_info)  # refresh every 3 seconds

    update_throughput_stats()
    update_network_info()
    root.mainloop()