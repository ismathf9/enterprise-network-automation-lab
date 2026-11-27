
# Enterprise Network Automation Lab
# Module 1: Simulated Network Health Check

devices = [
    {"hostname": "CORE-RTR-01", "vendor": "Cisco", "ip": "192.0.2.1", "status": "UP"},
    {"hostname": "CORE-RTR-02", "vendor": "Cisco", "ip": "192.0.2.2", "status": "DOWN"},
    {"hostname": "DIST-SW-01", "vendor": "Arista", "ip": "192.0.2.3", "status": "UP"},
    {"hostname": "DIST-SW-02", "vendor": "Arista", "ip": "192.0.2.4", "status": "DOWN"},
    {"hostname": "ACCESS-SW-01", "vendor": "Cisco", "ip": "192.0.2.5", "status": "UP"}
]

up_count = 0
down_count = 0

print("=" * 55)
print("ENTERPRISE NETWORK HEALTH REPORT (SIMULATED)")
print("=" * 55)

for device in devices:
    hostname = device["hostname"]
    status = device["status"]

    if status == "UP":
        print(f"[OK] {hostname} is operational")
        up_count += 1
    else:
        print(f"[ALERT] {hostname} requires investigation")
        down_count += 1

print("=" * 55)
print(f"Total devices: {len(devices)}")
print(f"Operational devices: {up_count}")
print(f"Failed devices: {down_count}")
print("=" * 55)

