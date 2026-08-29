# Pynet-Network-Analyser
PyNet is a lightweight network analysis desktop utility built with Python and CustomTkinter for quick network diagnostics. It displays real‑time connection status, local IP configuration details, adapter speed, and network throughput rates in a clean, minimal dashboard — designed purely for local network debugging in a singular window.

## Demo Screenshots
**Note:** Screenshots show offline mode to prevent accidental exposure of local or public IP information. Never share your public IP — this tool is intended solely for local network debugging.
<div style="display: flex;">
  <img src="demo/demo-screenshot.png" width="auto" />
</div>

## Features
- **IP Configuration Details** — shows Local IP, subnet mask, default gateway, DNS, and adapter information.
- **Public IP Lookup** — retrieves your external IP using online request through ipify.org.
- **Adapter Speed Data** — shows the link speed of your connected adapter.
- **Live Network Monitoring** — displays real-time download and upload rates.
- **Automatic Refresh** — updates all network data at a fixed interval.
- **Clean Dashboard UI** — modern CustomTkinter interface for quick debugging.

## How It Works
- **Detects Active Network Interface** — uses psutil to identify whether it's Wi-Fi, Ethernet, or Offline.
- **Collects Local Network data** — including local IP, subnet mask, default gateway, and DNS severs.
- **Fetches Public IP** — through an external API and determines online/offline status.
- **Retrieves Adapter Link Speed** — uses psutil to detect the active network interface and data speed.
- **Measures Network Throughput** — uses psutil to sample network I/O over a 1-second interval.
- **Updates the UI** — refreshes network data at a fixed interval and displays live data in the UI.

## Tech Stack
- **Python**
- **CustomTkinter** — UI framework for dashboard.
- **psutil** — network statistics and system information.
- **requests** — fetches external data for public IP lookup.
- **dnspython** — resolves DNS queries for ISP/Vendor.

## Installation
1. **Clone the Repository** — Clone the project to your local machine.
2. **Install Dependencies** — Run ```pip install -r requirements.txt``` to install all required packages.
3. **Launch Application** — Run ```py main.py``` to start the application.

## Usage
- **View Live Network Statistics** — including IP configuration details and real-time network speed rates.
- **Automatic Data Refresh** — network information updates continuously at a fixed interval.
- **Monitor Your Connection** — use the dashboard to observe your network in real-time for debugging.

## Future Improvements
- **Real speed test** — measure true download/upload rates alongside usage-based rates.
- **Historical Graphs** — plot download/upload rate activity over time.
- **ISP Information** — map public IPs to ISP/vendor names for clearer diagnostics.