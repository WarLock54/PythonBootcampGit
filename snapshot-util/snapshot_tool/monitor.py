# snapshot_tool/monitor.py

import os
import json
import time
import argparse
import subprocess
import platform


class SystemMonitor:
    """System monitor without psutil."""

    def __init__(self, interval=30, count=20, filename="snapshot.json"):
        self.interval = interval
        self.count = count
        self.filename = filename

    def get_snapshot(self):
        system = platform.system()
        snapshot = {
            "Tasks": {"total": 0, "running": 0, "sleeping": 0, "stopped": 0, "zombie": 0},
            "%CPU": {"user": 0.0, "system": 0.0, "idle": 0.0},
            "KiB Mem": {"total": 0, "free": 0, "used": 0},
            "KiB Swap": {"total": 0, "free": 0, "used": 0},
            "Timestamp": int(time.time())
        }

        try:
            if system == "Windows":
                out = subprocess.check_output("tasklist", shell=True).decode(errors="ignore").splitlines()
                snapshot["Tasks"]["total"] = len(out) - 3  # skip headers
                snapshot["Tasks"]["running"] = snapshot["Tasks"]["total"]
                cpu_load = subprocess.check_output("wmic cpu get loadpercentage", shell=True).decode(errors="ignore")
                for line in cpu_load.splitlines():
                    if line.strip().isdigit():
                        snapshot["%CPU"]["user"] = float(line.strip())
                        snapshot["%CPU"]["idle"] = 100.0 - snapshot["%CPU"]["user"]
                        break
                mem_info = subprocess.check_output("wmic OS get FreePhysicalMemory,TotalVisibleMemorySize /Value", shell=True).decode(errors="ignore")
                vals = {k: int(v) for k, v in [line.split("=") for line in mem_info.splitlines() if "=" in line]}
                snapshot["KiB Mem"]["total"] = vals.get("TotalVisibleMemorySize", 0)
                snapshot["KiB Mem"]["free"] = vals.get("FreePhysicalMemory", 0)
                snapshot["KiB Mem"]["used"] = snapshot["KiB Mem"]["total"] - snapshot["KiB Mem"]["free"]
            else:
                # For Linux/Mac
                snapshot["Tasks"]["total"] = int(subprocess.check_output("ps -e --no-headers | wc -l", shell=True).strip())
                cpu_info = subprocess.check_output("top -bn1 | grep 'Cpu(s)'", shell=True).decode()
                cpu_parts = [float(x.split()[0]) for x in cpu_info.replace(',', '.').split() if x.replace('.', '', 1).isdigit()]
                if cpu_parts:
                    snapshot["%CPU"]["user"] = cpu_parts[0]
                    snapshot["%CPU"]["system"] = cpu_parts[1]
                    snapshot["%CPU"]["idle"] = cpu_parts[-1]
                mem_info = subprocess.check_output("free -k", shell=True).decode().splitlines()
                parts = mem_info[1].split()
                snapshot["KiB Mem"]["total"], snapshot["KiB Mem"]["used"], snapshot["KiB Mem"]["free"] = map(int, parts[1:4])
        except Exception as e:
            snapshot["error"] = str(e)

        return snapshot

    def run(self):
        with open(self.filename, "w") as f:
            for _ in range(self.count):
                os.system("cls" if os.name == "nt" else "clear")
                snap = self.get_snapshot()
                print(json.dumps(snap, indent=2))
                json.dump(snap, f)
                f.write("\n")
                time.sleep(self.interval)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("-i", type=int, default=30, help="Interval between snapshots in seconds")
    parser.add_argument("-f", default="snapshot.json", help="Output file name")
    parser.add_argument("-n", type=int, default=20, help="Quantity of snapshots to output")
    args = parser.parse_args()

    monitor = SystemMonitor(interval=args.i, count=args.n, filename=args.f)
    monitor.run()


if __name__ == "__main__":
    main()
