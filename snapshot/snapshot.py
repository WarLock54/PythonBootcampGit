import argparse
import json
import os
import sys
import time
import psutil

class SystemMonitor:
    """
    A class to monitor system resources and create snapshots.
    """
    def get_snapshot(self):
        """
        Creates a snapshot of the current system state.
        """
        tasks_info = self._get_tasks_info()
        cpu_info = psutil.cpu_times_percent()
        mem_info = psutil.virtual_memory()
        swap_info = psutil.swap_memory()

        snapshot = {
            "Tasks": tasks_info,
            "%CPU": {
                "user": cpu_info.user,
                "system": cpu_info.system,
                "idle": cpu_info.idle,
            },
            "KiB Mem": {
                "total": mem_info.total // 1024,
                "free": mem_info.free // 1024,
                "used": mem_info.used // 1024,
            },
            "KiB Swap": {
                "total": swap_info.total // 1024,
                "free": swap_info.free // 1024,
                "used": swap_info.used // 1024,
            },
            "Timestamp": int(time.time()),
        }
        return snapshot

    def _get_tasks_info(self):
        """
        Helper method to get process/task statistics.
        """
        task_stats = {"total": 0, "running": 0, "sleeping": 0, "stopped": 0, "zombie": 0}
        for proc in psutil.process_iter(['status']):
            task_stats["total"] += 1
            status = proc.info['status']
            if status == psutil.STATUS_RUNNING:
                task_stats["running"] += 1
            elif status == psutil.STATUS_SLEEPING:
                task_stats["sleeping"] += 1
            elif status == psutil.STATUS_STOPPED:
                task_stats["stopped"] += 1
            elif status == psutil.STATUS_ZOMBIE:
                task_stats["zombie"] += 1
        return task_stats

    def run(self, interval, output_file, count):
        """
        Starts the monitoring loop.
        """
        # Clean file content when the script is started
        with open(output_file, "w") as f:
            f.write("")

        for _ in range(count):
            snapshot = self.get_snapshot()
            
            # Write to console
            os.system('clear' if os.name != 'nt' else 'cls')
            print(json.dumps(snapshot), end="\r")
            sys.stdout.flush()

            # Write to file
            with open(output_file, "a") as f:
                json.dump(snapshot, f)
                f.write("\n") # Separate snapshots by new line
            
            time.sleep(interval)

def main():
    """
    Main function to parse arguments and start the monitor.
    """
    parser = argparse.ArgumentParser(description="System monitoring tool.")
    parser.add_argument("-i", "--interval", help="Interval between snapshots in seconds", type=int, default=30)
    parser.add_argument("-f", "--file", help="Output file name", default="snapshot.json")
    parser.add_argument("-n", "--count", help="Quantity of snapshots to output", type=int, default=20)
    args = parser.parse_args()

    monitor = SystemMonitor()
    try:
        monitor.run(args.interval, args.file, args.count)
    except KeyboardInterrupt:
        print("\nMonitoring stopped by user.")
        sys.exit(0)

if __name__ == "__main__":
    main()