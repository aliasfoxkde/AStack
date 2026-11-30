import os
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ADAPTER = ROOT / "scripts" / "aegis_scan.sh"


class AegisAdapterTests(unittest.TestCase):
    def test_preserves_report_and_scanner_failure_status(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            temp = Path(temporary)
            bindir = temp / "bin"
            bindir.mkdir()
            executable = bindir / "aegis"
            executable.write_text(
                '#!/bin/sh\nprintf \'%s\\n\' "$@" > "$AEGIS_ARGS_FILE"\n'
                "printf '{\"findings\":[]}'\nexit 3\n",
                encoding="utf-8",
            )
            executable.chmod(0o755)
            report = temp / "reports" / "aegis.json"
            args_file = temp / "args.txt"
            env = {
                **os.environ,
                "AEGIS_ARGS_FILE": str(args_file),
                "PATH": f"{bindir}:{os.environ['PATH']}",
            }

            result = subprocess.run(
                [str(ADAPTER), ".", str(report)],
                cwd=ROOT,
                env=env,
                check=False,
                capture_output=True,
                text=True,
            )

            self.assertEqual(3, result.returncode)
            self.assertEqual('{"findings":[]}', report.read_text(encoding="utf-8"))
            self.assertEqual(
                ["--format", "json", "--config", "pipeline", "scan", "."],
                args_file.read_text(encoding="utf-8").splitlines(),
            )

    def test_reports_missing_aegis_without_failing_open(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            result = subprocess.run(
                [str(ADAPTER), ".", str(Path(temporary) / "report.json")],
                cwd=ROOT,
                env={"PATH": "/usr/bin:/bin"},
                check=False,
                capture_output=True,
                text=True,
            )

            self.assertEqual(127, result.returncode)
            self.assertIn("Aegis is not installed", result.stderr)


if __name__ == "__main__":
    unittest.main()
