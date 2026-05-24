import contextlib
import io
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

from rcw.cli import main
from rcw.storage import WorkbenchStore


class CliTests(unittest.TestCase):
    def test_runs_command_lists_sqlite_history(self):
        with tempfile.TemporaryDirectory() as tmp:
            db_path = Path(tmp) / "rcw.sqlite"
            store = WorkbenchStore(db_path)
            run_id = store.start_run(
                task_name="demo_history",
                config={"task_name": "demo_history"},
                output_dir=Path(tmp) / "outputs" / "demo",
                started_at=datetime(2026, 5, 22, 12, 0, tzinfo=timezone.utc),
            )
            store.finish_run(
                run_id,
                "completed",
                {"task_name": "demo_history", "status": "completed"},
                datetime(2026, 5, 22, 12, 1, tzinfo=timezone.utc),
            )

            stdout = io.StringIO()
            with contextlib.redirect_stdout(stdout):
                exit_code = main(["runs", "--database", str(db_path)])

            self.assertEqual(exit_code, 0)
            output = stdout.getvalue()
            self.assertIn("demo_history", output)
            self.assertIn("completed", output)


if __name__ == "__main__":
    unittest.main()
