import contextlib
import io
import unittest
from unittest.mock import patch

from scripts.gmail_check import main


class PreviewTests(unittest.TestCase):
    def test_offline_preview_needs_no_credentials(self):
        with patch("sys.argv", ["gmail_check"]), contextlib.redirect_stdout(io.StringIO()) as output:
            main()
        self.assertIn("Proposed reply:", output.getvalue())

    def test_live_empty_inbox_never_sends(self):
        with patch("sys.argv", ["gmail_check", "--live"]), patch("app.gmail.Gmail") as gmail:
            gmail.return_value.list_new_message_ids.return_value = []
            main()
        gmail.assert_called_once_with(prepare_labels=False)
        gmail.return_value.send_reply.assert_not_called()
