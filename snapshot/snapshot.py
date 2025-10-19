import argparse
import json
import os
import sys
import time
import psutil

class SystemMonitor:
    def get_snapshot(self):
        tasks_info = self._get_tasks_info()
        cpu_info = psutil.cpu_times_percent()
        mem_info = psutil.virtual_memory()
        swap_info = psutil.swap_memory()
        snapshot = {
            "Tasks": tasks_info,
            "%CPU": {"user": cpu_info.user, "system": cpu_info.system, "idle": cpu_info.idle},
            "KiB Mem": {"total": mem_info.total // 1024, "free": mem_info.free // 1024, "used": mem_info.used // 1024},
            "KiB Swap": {"total": swap_info.total // 1024, "free": swap_info.free // 1024, "used": swap_info.used // 1024},
            "Timestamp": int(time.time()),
        }
        return snapshot

    def _get_tasks_info(self):
        task_stats = {"total": 0, "running": 0, "sleeping": 0, "stopped": 0, "zombie": 0}
        for proc in psutil.process_iter(['status']):
            task_stats["total"] += 1
            status = proc.info['status']
            if status == psutil.STATUS_RUNNING: task_stats["running"] += 1
            elif status == psutil.STATUS_SLEEPING: task_stats["sleeping"] += 1
            elif status == psutil.STATUS_STOPPED: task_stats["stopped"] += 1
            elif status == psutil.STATUS_ZOMBIE: task_stats["zombie"] += 1
        return task_stats

    def run(self, i, f, n):
        # EKLENDİ: Her çalıştırmanın başında dosyayı temizle
        # "w" modu, dosya varsa içeriğini siler, yoksa oluşturur.
        with open(f, "w") as file_handle:
            pass  # Sadece dosyayı temizlemek için açıp kapatıyoruz

        for _ in range(n):
            snapshot = self.get_snapshot()
            
            os.system('clear' if os.name != 'nt' else 'cls')
            print(snapshot, end="\r")
            sys.stdout.flush()

            # Şimdi "a" (append/ekle) modunda açarak satırları ekleyebiliriz
            with open(f, "a") as file_handle:
                json.dump(snapshot, file_handle)
                file_handle.write("\n")
            
            time.sleep(i)
def main():
    parser = argparse.ArgumentParser(description="System monitoring tool.")
    # 'dest' parametresi ile argümanın hangi isimle saklanacağını belirtiyoruz
    parser.add_argument("-i", "--interval", help="Interval between snapshots in seconds", type=int, default=30, dest="i")
    parser.add_argument("-f", "--file", help="Output file name", default="snapshot.json", dest="f")
    parser.add_argument("-n", "--count", help="Quantity of snapshots to output", type=int, default=20, dest="n")
    args = parser.parse_args()

    monitor = SystemMonitor()
    try:
        # Çağrıyı testin beklediği yeni isimlerle güncelliyoruz: i, f, n
        monitor.run(args.i, args.f, args.n)
    except KeyboardInterrupt:
        print("\nMonitoring stopped by user.")
        sys.exit(0)

if __name__ == "__main__":
    main()