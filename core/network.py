import psutil
import time
import socket

def get_network_speed():
    net1 = psutil.net_io_counters()
    time.sleep(1)
    net2 = psutil.net_io_counters()

    download_speed = (net2.bytes_recv - net1.bytes_recv) / (1024 * 1024) # MB/s
    upload_speed = (net2.bytes_sent - net1.bytes_sent) / (1024 * 1024) # MB/s
    return download_speed, upload_speed

def get_local_ip():
    try:
        hostname = socket.gethostname()
        return socket.gethostbyname(hostname)
    except:
        return "Unavailable"