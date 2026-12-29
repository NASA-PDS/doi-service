"""Regression tests for the top-level DOI command."""

import subprocess
import sys
import unittest
from importlib.metadata import version

from pds_doi_service.core.actions.action import DOICoreAction


class CommandLineTestCase(unittest.TestCase):
    def test_version(self):
        """Report the installed version without starting the DOI service."""
        result = subprocess.run(
            [sys.executable, "-m", "pds_doi_service.core.cmd.pds_doi_cmd", "--version"],
            capture_output=True,
            text=True,
            check=True,
        )
        self.assertEqual(result.stdout.strip(), version("pds-doi-service"))
        self.assertEqual(result.stderr, "")

    def test_version_in_help(self):
        """Advertise the version option alongside the available actions."""
        parser = DOICoreAction.create_cmd_parser()
        self.assertIn("--version", parser.format_help())
