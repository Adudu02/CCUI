import io
import tempfile
import unittest
from contextlib import redirect_stderr
from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
from pathlib import Path
from unittest.mock import patch


loader = SourceFileLoader("cx_under_test", str(Path(__file__).with_name("cx")))
spec = spec_from_loader(loader.name, loader)
cx = module_from_spec(spec)
loader.exec_module(cx)


class PickerFlowTest(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.project = {"project": self.directory.name, "name": "project"}
        self.chat = {
            "project": self.directory.name,
            "session_id": "session-id",
            "last_key": 1,
            "title": "chat",
        }
        self.inventory = ([self.chat], [self.project])
        self.codex = patch.object(cx.shutil, "which", return_value="/usr/bin/codex")
        self.codex.start()

    def tearDown(self):
        self.codex.stop()
        self.directory.cleanup()

    def test_left_refreshes_project_picker(self):
        with (
            patch.object(cx, "load_inventory", side_effect=[self.inventory, self.inventory]) as load,
            patch.object(cx, "choose_project", side_effect=[("left", self.project), ("cancel", None)]),
        ):
            self.assertEqual(cx.main([]), 0)
        self.assertEqual(load.call_count, 2)

    def test_left_from_project_chat_returns_to_refreshed_projects(self):
        with (
            patch.object(cx, "load_inventory", side_effect=[self.inventory] * 3) as load,
            patch.object(cx, "choose_project", side_effect=[("enter", self.project), ("cancel", None)]),
            patch.object(cx, "choose_chat", return_value=("left", self.chat)),
        ):
            self.assertEqual(cx.main([]), 0)
        self.assertEqual(load.call_count, 3)

    def test_left_from_all_chats_enters_refreshed_project_picker(self):
        with (
            patch.object(cx, "load_inventory", side_effect=[self.inventory, self.inventory]) as load,
            patch.object(cx, "choose_chat", return_value=("left", self.chat)),
            patch.object(cx, "choose_project", return_value=("cancel", None)),
        ):
            self.assertEqual(cx.main(["--all"]), 0)
        self.assertEqual(load.call_count, 2)

    def test_active_project_chat_redisplays_same_chat_picker(self):
        with (
            patch.object(cx, "load_inventory", side_effect=[self.inventory] * 3) as load,
            patch.object(cx, "choose_project", return_value=("enter", self.project)),
            patch.object(cx, "choose_chat", side_effect=[("enter", self.chat), ("cancel", None)]),
            patch.object(cx, "session_writer_active", return_value=True),
            redirect_stderr(io.StringIO()),
        ):
            self.assertEqual(cx.main([]), 0)
        self.assertEqual(load.call_count, 3)

    def test_active_all_chat_redisplays_all_chats(self):
        with (
            patch.object(cx, "load_inventory", side_effect=[self.inventory, self.inventory]) as load,
            patch.object(cx, "choose_chat", side_effect=[("enter", self.chat), ("cancel", None)]),
            patch.object(cx, "session_writer_active", return_value=True),
            redirect_stderr(io.StringIO()),
        ):
            self.assertEqual(cx.main(["--all"]), 0)
        self.assertEqual(load.call_count, 2)

    def test_cancel_and_other_open_errors_exit(self):
        with (
            patch.object(cx, "load_inventory", return_value=self.inventory),
            patch.object(cx, "choose_project", return_value=("cancel", None)),
            patch.object(cx, "open_session") as open_session,
        ):
            self.assertEqual(cx.main([]), 0)
            open_session.assert_not_called()

        with (
            patch.object(cx, "load_inventory", return_value=self.inventory),
            patch.object(cx, "choose_project", return_value=("enter", self.project)),
            patch.object(cx, "choose_chat", return_value=("enter", self.chat)),
            patch.object(cx, "open_session", return_value=1),
        ):
            self.assertEqual(cx.main([]), 1)

    def test_last_active_session_remains_a_failure(self):
        with (
            patch.object(cx, "load_inventory", return_value=self.inventory),
            patch.object(cx, "choose_project", return_value=("enter", self.project)),
            patch.object(cx, "session_writer_active", return_value=True) as active,
            redirect_stderr(io.StringIO()),
        ):
            self.assertEqual(cx.main(["--last"]), 1)
        active.assert_called_once_with("session-id")


class EffectivePathTest(unittest.TestCase):
    def test_configured_remap_resolves_an_existing_destination(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "old-home"
            target = Path(directory) / "new-home"
            replacement = target / "project"
            replacement.mkdir(parents=True)
            raw = source / "project"
            with patch.dict(cx.os.environ, {"CX_HOME_REMAP": f"{source}:{target}"}):
                self.assertEqual(cx.effective_path(raw), (str(replacement), str(raw)))

    def test_existing_path_wins_over_configured_remap(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "old-home"
            target = Path(directory) / "new-home"
            raw = source / "project"
            raw.mkdir(parents=True)
            (target / "project").mkdir(parents=True)
            with patch.dict(cx.os.environ, {"CX_HOME_REMAP": f"{source}:{target}"}):
                self.assertEqual(cx.effective_path(raw), (str(raw), ""))

    def test_invalid_or_missing_remap_leaves_path_unchanged(self):
        raw = "/missing/project"
        for value in ("", "invalid", "relative:paths"):
            with self.subTest(value=value), patch.dict(cx.os.environ, {"CX_HOME_REMAP": value}):
                self.assertEqual(cx.effective_path(raw), (raw, ""))
        self.assertEqual(cx.effective_path(""), ("", ""))


if __name__ == "__main__":
    unittest.main()
