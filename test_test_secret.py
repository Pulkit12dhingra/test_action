import importlib
import os
import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

import test_secret


class TestSecretReporting(unittest.TestCase):
    def test_configured_secret_is_never_printed(self):
        output = StringIO()
        with patch.dict(os.environ, {"TEST_SECRET": "SAFE_TEST_SENTINEL"}, clear=True):
            with redirect_stdout(output):
                test_secret.main()

        self.assertEqual(output.getvalue(), "TEST_SECRET is configured.\n")
        self.assertNotIn("SAFE_TEST_SENTINEL", output.getvalue())

    def test_missing_secret_is_reported_without_value(self):
        output = StringIO()
        with patch.dict(os.environ, {}, clear=True):
            with redirect_stdout(output):
                test_secret.main()

        self.assertEqual(output.getvalue(), "TEST_SECRET is not configured.\n")

    def test_import_has_no_output_or_environment_side_effect(self):
        output = StringIO()
        with patch.dict(os.environ, {"TEST_SECRET": "SAFE_TEST_SENTINEL"}, clear=True):
            with redirect_stdout(output):
                importlib.reload(test_secret)

        self.assertEqual(output.getvalue(), "")


if __name__ == "__main__":
    unittest.main()
