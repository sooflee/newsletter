import os
import subprocess
import sys
import unittest


class ValidatorTests(unittest.TestCase):
    def test_issue_24_has_no_errors(self):
        env = {**os.environ, "PYTHONPATH": "src"}
        result = subprocess.run(
            [sys.executable, "-m", "current_regime.validate_issue", "24"],
            capture_output=True, text=True, env=env,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("0 error(s)", result.stdout)


if __name__ == "__main__":
    unittest.main()
