import sys
import os
import unittest
from unittest.mock import patch

# ✅ Paket yolunu elle ekle
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'snapshot-util')))

from snapshot_tool.monitor import SystemMonitor

class TestSnapshot(unittest.TestCase):
    """
    A simple placeholder test class.
    """
    def test_create_snapshot_keys(self):
        """
        Tests if the created snapshot dictionary contains all the required keys.
        """
        monitor = SystemMonitor()
        # We use 'patch' to avoid making real calls to psutil during the test.
        with patch('psutil.pids', return_value=[1, 2]), \
             patch('psutil.Process'), \
             patch('psutil.cpu_times_percent', return_value=unittest.mock.MagicMock(user=10.0, system=5.0, idle=85.0)), \
             patch('psutil.virtual_memory', return_value=unittest.mock.MagicMock(total=1024, free=512, used=512)), \
             patch('psutil.swap_memory', return_value=unittest.mock.MagicMock(total=1024, free=512, used=512)):
            
            snapshot = monitor.create_snapshot()
            
            # Check if all top-level keys exist
            self.assertIn("Tasks", snapshot)
            self.assertIn("%CPU", snapshot)
            self.assertIn("KiB Mem", snapshot)
            self.assertIn("KiB Swap", snapshot)
            self.assertIn("Timestamp", snapshot)

if __name__ == '__main__':
    unittest.main()
