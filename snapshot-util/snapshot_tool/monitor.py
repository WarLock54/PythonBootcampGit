import psutil
import time
import json
import argparse
import os
import collections

# You cannot import a file into itself. This circular import was removed.
# from snapshot_tool.monitor import SystemMonitor, run

class SystemMonitor:
    """
    A class to monitor system resources and create snapshots.
    """
    def _get_task_info(self):
        status_counts = collections.defaultdict(int)
        for pid in psutil.pids():
            try:
                p = psutil.Process(pid)
                status_counts[p.status()] += 1
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue
        
        tasks = {
            "total": len(psutil.pids()),
            "running": status_counts.get(psutil.STATUS_RUNNING, 0),
            "sleeping": status_counts.get(psutil.STATUS_SLEEPING, 0),
            "stopped": status_counts.get(psutil.STATUS_STOPPED, 0),
            "zombie": status_counts.get(psutil.STATUS_ZOMBIE, 0)
        }
        return tasks

    def _get_cpu_info(self):
        cpu = psutil.cpu_times_percent()
        return {"user": cpu.user, "system": cpu.system, "idle": cpu.idle}

    def _get_mem_info(self):
        mem = psutil.virtual_memory()
        return {"total": mem.total // 1024, "free": mem.free // 1024, "used": mem.used // 1024}

    def _get_swap_info(self):
        swap = psutil.swap_memory()
        return {"total": swap.total // 1024, "free": swap.free // 1024, "used": swap.used // 1024}

    def create_snapshot(self):
        snapshot = {
            "Tasks": self._get_task_info(),
            "%CPU": self._get_cpu_info(),
            "KiB Mem": self._get_mem_info(),
            "KiB Swap": self._get_swap_info(),
            "Timestamp": int(time.time())
        }
        return snapshot

def run():
    parser = argparse.ArgumentParser(description="System monitoring tool.")
    parser.add_argument("-i", "--interval", help="Interval between snapshots in seconds", type=int, default=30)
    parser.add_argument("-f", "--file", help="Output file name", default="snapshot.json")
    parser.add_argument("-n", "--quantity", help="Quantity of snapshots to output", type=int, default=20)
    args = parser.parse_args()

    # Clear the file content when the script starts.
    with open(args.file, "w") as f:
        pass

    monitor = SystemMonitor()
    clear_command = 'cls' if os.name == 'nt' else 'clear'

    for i in range(args.quantity):
        snapshot_data = monitor.create_snapshot()
        
        os.system(clear_command)
        print(json.dumps(snapshot_data), end="\r")

        with open(args.file, "a") as f:
            json.dump(snapshot_data, f)
            f.write('\n')

        if i < args.quantity - 1:
            time.sleep(args.interval)
    
    print("\nMonitoring finished.")
