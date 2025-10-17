import time
from snapshot_tool.monitor import SystemMonitor

def test_snapshot_structure_and_timestamp():
    """
    Anlık görüntünün yapısını ve zaman damgasının doğruluğunu test eder.
    """
    monitor = SystemMonitor()

    # 1. Snapshot oluşturmadan hemen önceki zamanı al
    time_before = int(time.time())

    # Anlık görüntüyü oluştur
    snapshot = monitor.create_snapshot()

    # 3. Snapshot oluşturduktan hemen sonraki zamanı al
    time_after = int(time.time())

    # Anlık görüntünün temel anahtarları içerdiğini kontrol et
    assert "Tasks" in snapshot
    assert "%CPU" in snapshot
    assert "KiB Mem" in snapshot
    assert "KiB Swap" in snapshot
    assert "Timestamp" in snapshot

    # Zaman damgasının türünün integer olduğunu kontrol et
    assert isinstance(snapshot["Timestamp"], int)

    # 4. Zaman damgasının beklenen aralıkta olduğunu doğrula
    # Bu, zamanın dondurulmasına gerek kalmadan doğruluğu kanıtlar.
    assert time_before <= snapshot["Timestamp"] <= time_after

    print(f"\nTimestamp test successful: {time_before} <= {snapshot['Timestamp']} <= {time_after}")