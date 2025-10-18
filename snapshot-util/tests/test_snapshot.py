import time
from snapshot_tool.monitor import SystemMonitor
from unittest.mock import patch

def test_snapshot_structure_and_timestamp():
    """
    Anlık görüntünün yapısını ve zaman damgasının doğruluğunu test eder.
    'freezegun' kütüphanesine ihtiyaç duymaz.
    """
    monitor = SystemMonitor()

    # Anlık görüntü oluşturmadan hemen önceki zamanı al
    time_before = int(time.time())

    # Anlık görüntüyü oluştur
    snapshot = monitor.create_snapshot()

    # Anlık görüntü oluşturduktan hemen sonraki zamanı al
    time_after = int(time.time())

    # 1. Anlık görüntünün beklenen anahtarları içerdiğini kontrol et
    assert "Tasks" in snapshot
    assert "%CPU" in snapshot
    assert "KiB Mem" in snapshot
    assert "KiB Swap" in snapshot
    assert "Timestamp" in snapshot

    # 2. Zaman damgasının türünün integer olduğunu kontrol et
    assert isinstance(snapshot["Timestamp"], int)

    # 3. Zaman damgasının, fonksiyonun çalıştığı kısa zaman aralığında olduğunu doğrula
    assert time_before <= snapshot["Timestamp"] <= time_after