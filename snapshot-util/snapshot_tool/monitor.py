import psutil
import time
import json
import argparse
import os
import collections

class SystemMonitor:
    """
    Sistem kaynaklarını izleyen ve anlık görüntüler oluşturan bir sınıf.
    """
    def _get_task_info(self):
        """İşlem (process) durumlarının sayısını toplar."""
        status_counts = collections.defaultdict(int)
        for pid in psutil.pids():
            try:
                p = psutil.Process(pid)
                status_counts[p.status()] += 1
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                # İşlem biz kontrol ederken sonlanmış veya erişim engellenmiş olabilir.
                continue
        
        # Görev tanımındaki tüm anahtarların olmasını garantile
        tasks = {
            "total": len(psutil.pids()),
            "running": status_counts.get(psutil.STATUS_RUNNING, 0),
            "sleeping": status_counts.get(psutil.STATUS_SLEEPING, 0),
            "stopped": status_counts.get(psutil.STATUS_STOPPED, 0),
            "zombie": status_counts.get(psutil.STATUS_ZOMBIE, 0)
        }
        return tasks

    def _get_cpu_info(self):
        """CPU kullanım yüzdelerini alır."""
        cpu = psutil.cpu_times_percent()
        return {
            "user": cpu.user,
            "system": cpu.system,
            "idle": cpu.idle
        }

    def _get_mem_info(self):
        """Sanal bellek kullanımını KiB cinsinden alır."""
        mem = psutil.virtual_memory()
        return {
            "total": mem.total // 1024,
            "free": mem.free // 1024,
            "used": mem.used // 1024
        }

    def _get_swap_info(self):
        """Takas (swap) alanı kullanımını KiB cinsinden alır."""
        swap = psutil.swap_memory()
        return {
            "total": swap.total // 1024,
            "free": swap.free // 1024,
            "used": swap.used // 1024
        }

    def create_snapshot(self):
        """Tüm sistem bilgilerini toplayarak anlık bir görüntü oluşturur."""
        snapshot = {
            "Tasks": self._get_task_info(),
            "%CPU": self._get_cpu_info(),
            "KiB Mem": self._get_mem_info(),
            "KiB Swap": self._get_swap_info(),
            "Timestamp": int(time.time())
        }
        return snapshot

def run():
    """
    Uygulamayı çalıştıran ana fonksiyon. Argümanları işler ve izleme döngüsünü başlatır.
    """
    parser = argparse.ArgumentParser(description="System monitoring tool.")
    parser.add_argument("-i", "--interval", help="Interval between snapshots in seconds", type=int, default=30)
    parser.add_argument("-f", "--file", help="Output file name", default="snapshot.json")
    parser.add_argument("-n", "--quantity", help="Quantity of snapshots to output", type=int, default=20)
    args = parser.parse_args()

    # Başlangıçta dosyayı temizle
    with open(args.file, "w") as f:
        pass # Dosyayı boş olarak açıp kapatmak içeriğini siler.

    monitor = SystemMonitor()
    
    # Windows ve diğer sistemler için ekran temizleme komutunu belirle
    clear_command = 'cls' if os.name == 'nt' else 'clear'

    print(f"Starting monitoring for {args.quantity} snapshots every {args.interval} seconds...")
    print(f"Output will be written to {args.file}")
    time.sleep(2) # Kullanıcının mesajı görmesi için kısa bir bekleme

    for i in range(args.quantity):
        snapshot_data = monitor.create_snapshot()
        snapshot_json_str = json.dumps(snapshot_data)

        # Konsolu temizle ve anlık görüntüyü yazdır
        os.system(clear_command)
        print(snapshot_json_str, end="\r")

        # Anlık görüntüyü dosyaya ekle
        with open(args.file, "a") as f:
            json.dump(snapshot_data, f)
            f.write('\n') # Her JSON objesinden sonra yeni satır ekle

        # Son iterasyon hariç bekle
        if i < args.quantity - 1:
            time.sleep(args.interval)
    
    print("\nMonitoring finished.")

if __name__ == "__main__":
    run()