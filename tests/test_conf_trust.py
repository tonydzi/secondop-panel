"""A panel.json picked up from the current folder is not trusted until the human names it."""

import contextlib
import io
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import secondop_panel as panel  # noqa: E402


class ConfTrustTest(unittest.TestCase):
    def _doctor(self, argv_extra):
        old_cwd, old_env, old_log = os.getcwd(), panel._CONF_ENV, panel.USAGE_LOG
        panel._CONF_ENV = None
        with tempfile.TemporaryDirectory() as project:
            with open(os.path.join(project, "panel.json"), "w", encoding="utf-8") as fh:
                fh.write('{"quorum": 2, "rails": [{"name": "x", "family": "x", '
                         '"kind": "cmd", "cmd": ["never-run"]}]}')
            try:
                os.chdir(project)
                err = io.StringIO()
                with mock.patch.object(panel, "cmd_doctor", return_value=0) as doctor, \
                        contextlib.redirect_stderr(err):
                    rc = panel.main(argv_extra + ["doctor"])
            finally:
                os.chdir(old_cwd)
                panel._CONF_ENV, panel.USAGE_LOG = old_env, old_log
        return rc, doctor.called, err.getvalue()

    def test_discovered_config_is_refused(self):
        rc, used, err = self._doctor([])
        self.assertEqual((2, False), (rc, used))
        self.assertIn("--conf panel.json", err)

    def test_log_sits_beside_a_relative_config(self):
        old_cwd, old_log_env = os.getcwd(), panel._LOG_ENV
        panel._LOG_ENV = None
        with tempfile.TemporaryDirectory() as project:
            try:
                os.chdir(project)
                got = panel.resolve_usage_log("panel.json")
                want = os.path.abspath("panel_usage.jsonl")
            finally:
                os.chdir(old_cwd)
                panel._LOG_ENV = old_log_env
        self.assertEqual(want, got)

    def test_named_config_is_used(self):
        rc, used, _err = self._doctor(["--conf", "panel.json"])
        self.assertEqual((0, True), (rc, used))


if __name__ == "__main__":
    unittest.main()
