from prometheus_client import start_http_server, Gauge
import time
import yaml

from system_monitor import get_system_metrics
from log_monitor import scan_logs
from alert import send_alert

# Load config
with open("config.yaml") as f:
    config = yaml.safe_load(f)

# Prometheus Metrics
cpu_gauge = Gauge("system_cpu_usage", "CPU Usage")
mem_gauge = Gauge("system_memory_usage", "Memory Usage")
disk_gauge = Gauge("system_disk_usage", "Disk Usage")

start_http_server(8000)

print("Metrics running on port 8000")

while True:
    cpu, mem, disk = get_system_metrics()

    cpu_gauge.set(cpu)
    mem_gauge.set(mem)
    disk_gauge.set(disk)

    # Threshold Alerts
    if cpu > config["cpu_threshold"]:
        send_alert(config["slack_webhook"], f"High CPU Usage: {cpu}%")

    if mem > config["memory_threshold"]:
        send_alert(config["slack_webhook"], f"High Memory Usage: {mem}%")

    if disk > config["disk_threshold"]:
        send_alert(config["slack_webhook"], f"High Disk Usage: {disk}%")

    time.sleep(10)
