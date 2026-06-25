"""
cpu_monitor.py — AI Linux System Monitor
Terminal dashboard + Flask-ready snapshot module.

Usage:
  Terminal mode : python3 cpu_monitor.py
  Flask import  : from terminal.cpu_monitor import get_system_snapshot
"""

import psutil
import time
import os
import platform
import socket
from datetime import timedelta

# ================================================================
# CONSTANTS  (change these instead of hunting through the code)
# ================================================================

REFRESH_INTERVAL   = 5        # seconds between screen updates
BAR_LENGTH         = 30       # width of the ASCII progress bar
LOW_THRESHOLD      = 40       # % below which usage is "LOW"
HIGH_THRESHOLD     = 75       # % above which usage is "HIGH"
DASHBOARD_WIDTH    = 60       # width of separator lines


# ================================================================
# UI HELPERS
# ================================================================

def clear_screen():
    """Clear the terminal screen cross-platform."""
    os.system("clear" if os.name != "nt" else "cls")


def bar(percent, length=BAR_LENGTH):
    """Return an ASCII progress bar for a given percentage."""
    percent = max(0, min(100, percent))          # clamp 0-100
    filled  = int((percent / 100) * length)
    return "█" * filled + "░" * (length - filled)


def status_label(percent):
    """
    Return a (label, emoji) tuple based on usage level.
    LOW < 40 %, MODERATE 40-75 %, HIGH > 75 %
    """
    if percent < LOW_THRESHOLD:
        return "LOW",      "🟢"
    elif percent < HIGH_THRESHOLD:
        return "MODERATE", "🟡"
    else:
        return "HIGH",     "🔴"


def section(title):
    """Print a formatted section header."""
    print("\n" + "=" * DASHBOARD_WIDTH)
    print(f"{title}")
    print("=" * DASHBOARD_WIDTH)


def format_gb(value):
    """Format a float as a GB string."""
    return f"{value:.2f} GB"


# ================================================================
# SYSTEM DATA  (each function returns a plain dict — Flask-safe)
# ================================================================

def get_cpu():
    """
    Return CPU usage percent.
    interval=0.5 gives a real measurement (not cached).
    """
    return psutil.cpu_percent(interval=0.5)


def get_ram():
    """Return RAM stats as a dict (GB values + percent)."""
    mem = psutil.virtual_memory()
    return {
        "total":   round(mem.total   / (1024 ** 3), 2),
        "used":    round(mem.used    / (1024 ** 3), 2),
        "free":    round(mem.available / (1024 ** 3), 2),
        "percent": mem.percent,
    }


def get_disk():
    """Return disk usage stats for '/' as a dict."""
    d = psutil.disk_usage("/")
    return {
        "total":   round(d.total / (1024 ** 3), 2),
        "used":    round(d.used  / (1024 ** 3), 2),
        "free":    round(d.free  / (1024 ** 3), 2),
        "percent": d.percent,
    }


def get_network():
    """
    Return network upload/download speed in KB/s.
    Takes two samples 0.5 s apart to calculate rate.
    """
    try:
        n1 = psutil.net_io_counters()
        time.sleep(0.5)
        n2 = psutil.net_io_counters()
        return {
            "upload_kbps":   round((n2.bytes_sent - n1.bytes_sent) / 1024 / 0.5, 1),
            "download_kbps": round((n2.bytes_recv - n1.bytes_recv) / 1024 / 0.5, 1),
        }
    except Exception:
        return {"upload_kbps": 0.0, "download_kbps": 0.0}


def get_system_info():
    """Return static system information (hostname, OS, uptime)."""
    try:
        uptime_seconds = time.time() - psutil.boot_time()
        uptime_str     = str(timedelta(seconds=int(uptime_seconds)))
    except Exception:
        uptime_str = "N/A"

    return {
        "hostname": socket.gethostname(),
        "os":       platform.system() + " " + platform.release(),
        "uptime":   uptime_str,
        "python":   platform.python_version(),
    }


# ================================================================
# SNAPSHOT  (single call used by both terminal + Flask API)
# ================================================================

def get_system_snapshot():
    """
    Collect all metrics and return as one dict.
    This is the function Flask imports — it never prints anything.
    """
    return {
        "cpu":     get_cpu(),
        "ram":     get_ram(),
        "disk":    get_disk(),
        "network": get_network(),
        "system":  get_system_info(),
    }


# ================================================================
# TERMINAL DASHBOARD
# ================================================================

def run_dashboard():
    """
    Run the live terminal dashboard.
    Called only when this file is executed directly.
    Flask imports never reach this function.
    """
    print("SYSTEM MONITOR STARTED (INDUSTRY MODE)")
    print("Press CTRL + C to exit\n")

    try:
        while True:
            clear_screen()

            # --- collect data via snapshot ---
            data    = get_system_snapshot()
            cpu     = data["cpu"]
            ram     = data["ram"]
            disk    = data["disk"]
            net     = data["network"]
            sysinfo = data["system"]

            # --- status labels ---
            cpu_state,  cpu_icon  = status_label(cpu)
            ram_state,  ram_icon  = status_label(ram["percent"])
            disk_state, disk_icon = status_label(disk["percent"])

            # --- render dashboard ---
            section("🖥  SYSTEM PERFORMANCE DASHBOARD")

            # CPU
            print(f"\nCPU  : {cpu:6.2f}%  {cpu_icon} {cpu_state}")
            print(f"[{bar(cpu)}]")

            # RAM
            print(f"\nRAM  : {ram['percent']:6.2f}%  {ram_icon} {ram_state}")
            print(f"[{bar(ram['percent'])}]")
            print(f"Used : {format_gb(ram['used'])} / {format_gb(ram['total'])}")
            print(f"Free : {format_gb(ram['free'])}")

            # Disk
            print(f"\nDISK : {disk['percent']:6.2f}%  {disk_icon} {disk_state}")
            print(f"[{bar(disk['percent'])}]")
            print(f"Used : {format_gb(disk['used'])} / {format_gb(disk['total'])}")
            print(f"Free : {format_gb(disk['free'])}")

            # Network
            section("🌐  NETWORK")
            print(f"Upload   : {net['upload_kbps']:8.1f} KB/s")
            print(f"Download : {net['download_kbps']:8.1f} KB/s")

            # System info
            section("ℹ️   SYSTEM INFO")
            print(f"Hostname : {sysinfo['hostname']}")
            print(f"OS       : {sysinfo['os']}")
            print(f"Uptime   : {sysinfo['uptime']}")
            print(f"Python   : {sysinfo['python']}")

            # Footer
            print("\n" + "-" * DASHBOARD_WIDTH)
            print(f"Live Monitoring | Refresh: {REFRESH_INTERVAL}s | CTRL+C to stop")

            time.sleep(REFRESH_INTERVAL)

    except KeyboardInterrupt:
        clear_screen()
        print("System Monitor Stopped Cleanly ✔")


# ================================================================
# ENTRY POINT  — only runs dashboard when executed directly.
#               Flask imports this file without triggering it.
# ================================================================

if __name__ == "__main__":
    run_dashboard()
