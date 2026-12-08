#!/usr/bin/env python3
"""Print the network icon, download speed and tooltip as JSON (for deflisten).

The tooltip gives the interface (and the Wi-Fi network, if any), the download
and upload speeds and the local IP address.
"""
import json
import socket
import subprocess
import time
from pathlib import Path

INTERVAL = 5  # seconds

ICON_WIRED = "\U000f0002"
ICON_WIFI = "\U000f05a9"
ICON_OFFLINE = "\U000f0be1"


def default_interface():
    with open("/proc/net/route") as routes:
        next(routes)
        fields = [line.split() for line in routes]
    defaults = [(int(f[6]), f[0]) for f in fields if f[1] == "00000000"]
    return min(defaults)[1] if defaults else None


def human_speed(bytes_per_second):
    value = bytes_per_second / 1024
    for unit in "KMG":
        if value < 1000 or unit == "G":
            return f"{value:.1f}{unit}" if value < 10 else f"{value:.0f}{unit}"
        value /= 1024


def local_ip():
    """Source address of the default route; a UDP connect sends nothing."""
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as probe:
        try:
            probe.connect(("192.0.2.1", 9))
        except OSError:
            return "?"
        return probe.getsockname()[0]


def wifi_name(interface):
    """SSID the interface is connected to, or "" if unknown."""
    link = subprocess.run(["iw", "dev", interface, "link"], capture_output=True, text=True).stdout
    return next((line.split(":", 1)[1].strip() for line in link.splitlines() if line.strip().startswith("SSID:")), "")


def read_bytes(path, direction):
    return int((path / f"statistics/{direction}_bytes").read_text())


previous_interface, previous_rx, previous_tx = None, 0, 0
while True:
    icon, speed, tooltip = ICON_OFFLINE, "", "Hors ligne"
    interface = default_interface()
    if interface:
        path = Path("/sys/class/net", interface)
        rx, tx = read_bytes(path, "rx"), read_bytes(path, "tx")
        wireless = (path / "wireless").exists()
        icon = ICON_WIFI if wireless else ICON_WIRED
        same = interface == previous_interface
        speed = human_speed((rx - previous_rx if same else 0) / INTERVAL)
        upload = human_speed((tx - previous_tx if same else 0) / INTERVAL)
        previous_interface, previous_rx, previous_tx = interface, rx, tx
        name = wifi_name(interface) if wireless else ""
        label = f"{interface} (Wi-Fi « {name} »)" if name else interface
        tooltip = f"Interface : {label}\n↓ {speed}/s  ↑ {upload}/s\nIP : {local_ip()}"
    tooltip += "\nClic : gérer les connexions"
    print(json.dumps({"icon": icon, "speed": speed, "tooltip": tooltip}, ensure_ascii=False), flush=True)
    time.sleep(INTERVAL)
