import customtkinter as ctk
import os, sys
from core.network import get_network_speed, get_link_speed, get_interface_name, get_local_ip, get_subnet_mask, get_gateway, get_dns_servers, get_public_ip

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

# ----- Globals -----
bg = "#0E111B"
pad_y = 2
values = {}
# ----- Window Setup -----
ctk.set_appearance_mode("dark")
root = ctk.CTk()
root.iconbitmap(resource_path("gui/favicon.ico"))
root.title("PyNet - Network Analyser")
root.resizable(False, False)
root.configure(fg_color=bg)

def add_title(frame, text):
    title = ctk.CTkLabel(frame, text=text, font=("Arial", 14, "bold"))
    title.pack(anchor="w")    
    return title

def add_divider(frame, pad_y):
    divider = ctk.CTkCanvas(frame, height=1, bg="#fff", highlightthickness=0)
    divider.pack(fill="x", pady=pad_y)
    divider.create_rectangle(0, 0, 500, 1, fill="#fff", outline="")
    return divider

def add_row(frame, label_text):
    row = ctk.CTkFrame(frame, fg_color="transparent")
    row.pack(anchor="w", pady=pad_y)
    label = ctk.CTkLabel(row, text=label_text + ": ", font=("Arial", 12, "bold"))
    label.pack(side="left")
    value = ctk.CTkLabel(row, font=("Arial", 12))
    value.pack(side="left")
    return value

# ----- Get Network Info -----
def get_network_info():
    values["interface"].configure(text=get_interface_name())
    values["ip"].configure(text=get_local_ip())
    values["subnet"].configure(text=get_subnet_mask())
    values["gateway"].configure(text=get_gateway())
    dns_servers = get_dns_servers()
    values["dns"].configure(text=" ".join(dns_servers) if isinstance(dns_servers, (list)) else dns_servers)
    values["public_ip"].configure(text=get_public_ip())
    root.after(10000, get_network_info) # Refresh every 10s

# ----- Get Network Rates -----
def get_network_rates():
    link_speed = get_link_speed()
    values["link_speed"].configure(text=f"{link_speed} GB/s" if isinstance(link_speed, (int, float)) else link_speed)
    download, upload = get_network_speed()
    values["download"].configure(text=f"{download} MB/s")
    values["upload"].configure(text=f"{upload} MB/s")
    root.after(5000, get_network_rates) # Refresh every 5s  

def launch():
    # ----- Inner Frame -----
    frame = ctk.CTkFrame(root, fg_color=bg)
    frame.pack(padx=8, pady=20, fill="both", expand=True)
    # ----- Network Info -----
    add_title(frame, "Network Info")
    add_divider(frame, pad_y)
    values["interface"] = add_row(frame, "Connection")
    values["ip"] = add_row(frame, "IP Address")  
    values["subnet"] = add_row(frame, "Subnet Mask")
    values["gateway"] = add_row(frame, "Gateway") 
    values["dns"] = add_row(frame, "DNS") 
    values["public_ip"] = add_row(frame, "Public IP") 
    # ----- Network Speed -----
    add_title(frame, "Network Speed")
    add_divider(frame, pad_y)
    values["link_speed"] = add_row(frame, "Link Speed")    
    values["download"] = add_row(frame, "Download")
    values["upload"] = add_row(frame, "Upload")
    # ----- Calculate Window Size -----
    root.update_idletasks()
    width = 250
    height = frame.winfo_reqheight() + 40
    root.geometry(f"{width}x{height}")
    # ----- Get Network Data -----   
    get_network_rates()
    get_network_info()
    root.mainloop()