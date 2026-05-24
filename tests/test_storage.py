import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

from rcw.storage import WorkbenchStore


class StorageTests(unittest.TestCase):
    def test_run_lifecycle(self):
        with tempfile.TemporaryDirectory() as tmp:
            db_path = Path(tmp) / "rcw.sqlite"
            store = WorkbenchStore(db_path)
            run_id = store.start_run(
                task_name="demo",
                config={"task_name": "demo"},
                output_dir=Path(tmp) / "out",
                started_at=datetime.now(timezone.utc),
            )
            store.finish_run(run_id, "completed", {"ok": True}, datetime.now(timezone.utc))
            runs = store.list_runs()
            self.assertEqual(len(runs), 1)
            self.assertEqual(runs[0]["status"], "completed")


if __name__ == "__main__":
    unittest.main()

