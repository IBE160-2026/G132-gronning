"""Passordverktøyet avviser terminaler som ikke skjuler inndata."""
import io
import unittest
from unittest.mock import patch
import getpass

from scripts import create_password_hash


class PasswordHashScriptTest(unittest.TestCase):
    def test_echo_fallback_is_rejected_before_reading(self):
        output = io.StringIO()
        with patch.object(create_password_hash, 'getpass', getpass.fallback_getpass), \
                patch('getpass._raw_input') as read, \
                patch('sys.stdout', output), patch('sys.stderr', output):
            with self.assertRaisesRegex(SystemExit, 'Skjult passordinndata'):
                create_password_hash.main()
            read.assert_not_called()
        self.assertEqual(output.getvalue(), '')
