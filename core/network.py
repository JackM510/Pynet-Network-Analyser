import psutil
import time
import socket
import requests
import dns.resolver
import subprocess
import platform

# ----- Global Cached Values -----
cached_interface = None
cached_interface_time = 0
cached_public_ip = None
cached_public_ip_time = 0

def get_interface_name():
    # Check for cached Interface
    global cached_interface, cached_interface_time
    if time.time() - cached_interface_time < 2:
        return cached_interface
    try:
        stats = psutil.net_if_stats()
        addrs = psutil.net_if_addrs()
        active_iface = None
        # Check interface connections
        for iface, data in stats.items():
            # Skip this interface if not connected
            if not data.isup:
                continue
            # Check for a valid IPv4
            for addr in addrs.get(iface, []):
                if addr.family == socket.AF_INET:
                    ip = addr.address
                    if ip.startswith("127.") or ip.startswith("169.") or ip.startswith("172."):
                        continue
                    active_iface = iface.lower()
        # No interface (offline)
        if active_iface is None:
            cached_interface = "Offline"
            cached_interface_time = time.time()
            return cached_interface
        # Interface connected (Wi-Fi or Ethernet)
        name = active_iface
        if "wi-fi" in name or "wifi" in name or "wlan" in name or "wlp" in name:
            iface_type = "Wi-Fi"
        elif "ethernet" in name or name.startswith("eth") or name.startswith("en"):
            iface_type = "Ethernet"
        else:
            iface_type = "Unknown"
        # Interface connected (no internet access)
        if is_offline():
            cached_interface =  f"{iface_type} (No Internet)"
        else:
            cached_interface = iface_type
    except:
        cached_interface =  "N/A"
    cached_interface_time = time.time()
    return cached_interface

def get_local_ip():
    try:
        hostname = socket.gethostname()
        return socket.gethostbyname(hostname)
    except:
        return "N/A"

def get_subnet_mask():
    try:
        if is_offline():
            return "N/A"
        else:
            for iface, address in psutil.net_if_addrs().items():
                for addr in address:
                    if addr.family == socket.AF_INET:
                        return addr.netmask
            return "N/A"
    except: 
        return "N/A"

def get_gateway():
    try:
        if platform.system() == "Windows":
            output = subprocess.check_output("ipconfig", shell=True).decode()
            for line in output.splitlines():
                if "Default Gateway" in line:
                    gw = line.split(":")[1].strip()
                    if gw:
                        return gw
        else:
            output = subprocess.check_output("ip route", shell=True).decode()
            for line in output.splitlines():
                if line.startswith("default"):
                    return line.split()[2]
        return "N/A"
    except:
        return "N/A"

def get_dns_servers(): 
    try:
        if is_offline():
            return "N/A"
        else:
            return dns.resolver.Resolver().nameservers
    except: 
        return "N/A"

def get_public_ip():
    # Check for cached Public IP
    global cached_public_ip, cached_public_ip_time
    if time.time() - cached_public_ip_time < 2:
        return cached_public_ip
    try: 
        ip = requests.get("https://api.ipify.org", timeout=3).text
        cached_public_ip = ip if ip else "Offline"
    except:
        cached_public_ip = "Offline"
    cached_public_ip_time = time.time()
    return cached_public_ip

def is_offline():
    return get_public_ip() == "Offline"

def get_network_speed():
    net1 = psutil.net_io_counters()
    time.sleep(1)
    net2 = psutil.net_io_counters()
    download_speed = (net2.bytes_recv - net1.bytes_recv) / (1024 * 1024) # Mbps
    upload_speed = (net2.bytes_sent - net1.bytes_sent) / (1024 * 1024) # Mbps
    return round(download_speed, 2), round(upload_speed, 2)

def get_link_speed():
    try:
        # No interface (speed N/A)
        iface = get_interface_name()
        if iface in ("Offline", "N/A", "Unknown"):
            return "N/A"
        # Interface connected (get speed)
        stats = psutil.net_if_stats()
        for iface, data in stats.items():
            if data.isup and iface.lower() not in ("loopback", "lo"):
                if data.speed > 0:
                    return round(data.speed / 1000, 2)  # Gbps
        return "N/A"
    except:
        return "N/A"