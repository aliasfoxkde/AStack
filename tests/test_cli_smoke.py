import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class CommandSmokeTests(unittest.TestCase):
    def test_resolver_starts_and_returns_empty_default_selection(self) -> None:
        result = subprocess.run(
            [sys.executable, "scripts/resolve_adapter.py", "--task", "web"],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
        )

        self.assertEqual([], json.loads(result.stdout)["adapters"])


if __name__ == "__main__":
    unittest.main()
