import psutil

def get_system_metrics():
    cpu = psutil.cpu_percent(1)
    memory = psutil.virtual_memory().percent
    disk = psutil.disk_usage("/").percent

    return cpu, memory, disk
