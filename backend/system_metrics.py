import psutil
import platform
import time
from datetime import datetime


# -------------------------------
# CPU METRICS
# -------------------------------
def get_cpu_usage():
  
    return {
        "percent": psutil.cpu_percent(interval=0.5),
        "cores_logical": psutil.cpu_count(logical=True),
        "cores_physical": psutil.cpu_count(logical=False),
        "frequency": psutil.cpu_freq()._asdict() if psutil.cpu_freq() else None
    }


# -------------------------------
# MEMORY METRICS
# -------------------------------
def get_memory_usage():
    mem = psutil.virtual_memory()

    return {
        "total": mem.total,
        "available": mem.available,
        "used": mem.used,
        "free": mem.free,
        "percent": mem.percent
    }


# -------------------------------
# DISK METRICS
# -------------------------------
def get_disk_usage():
    disk = psutil.disk_usage('/')

    return {
        "total": disk.total,
        "used": disk.used,
        "free": disk.free,
        "percent": disk.percent
    }


# -------------------------------
# SYSTEM INFO
# -------------------------------
def get_system_info():
    boot_time = psutil.boot_time()
    uptime_seconds = time.time() - boot_time

    return {
        "system": platform.system(),
        "node": platform.node(),
        "release": platform.release(),
        "version": platform.version(),
        "machine": platform.machine(),
        "processor": platform.processor(),
        "boot_time": datetime.fromtimestamp(boot_time).isoformat(),
        "uptime_seconds": int(uptime_seconds)
    }


# -------------------------------
# FULL METRICS (MAIN API RESPONSE)
# -------------------------------
def get_all_metrics():
 
    return {
    "timestamp": datetime.utcnow().isoformat(),
    "cpu": get_cpu_usage(),
    "memory": get_memory_usage(),
    "disk": get_disk_usage(),
    "network": get_network_usage(),
    "temperature": get_cpu_temperature(),
    "processes": get_top_processes(),
    "system": get_system_info()
}





# -------------------------------
# NETWORK METRICS
# -------------------------------
def get_network_usage():
    net = psutil.net_io_counters()

    return {
        "bytes_sent": net.bytes_sent,
        "bytes_recv": net.bytes_recv,
        "packets_sent": net.packets_sent,
        "packets_recv": net.packets_recv
    }













def get_cpu_temperature():
    try:
        temps = psutil.sensors_temperatures()

        if not temps:
            return {"available": False}

        for name, entries in temps.items():
            if entries:
                return {
                    "available": True,
                    "sensor": name,
                    "current": entries[0].current
                }

        return {"available": False}

    except Exception:
        return {"available": False}








def get_top_processes(limit=5):
    processes = []

    for proc in psutil.process_iter(
        ['pid', 'name', 'cpu_percent', 'memory_percent']
    ):
        try:
            processes.append(proc.info)
        except:
            pass

    processes = sorted(
        processes,
        key=lambda x: x['memory_percent'],
        reverse=True
    )

    return processes[:limit]



