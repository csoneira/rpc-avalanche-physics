"""Regression checks for the handover format, independent of scientific code."""
import importlib.util
from pathlib import Path
import tempfile
import unittest

spec = importlib.util.spec_from_file_location(
    "check_handoff", Path(__file__).resolve().parents[1] / "check_handoff.py"
)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

class HandoffTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for file in ("packet.md", "record.md"):
            (self.root / file).touch()
        self.valid = (
            "# Current handover\nSequence: 1\nStatus: READY\nOwner: CODEX\n"
            "Packet: [P](packet.md)\nBase: " + "a" * 40 + "\n"
            "Evidence: [review](record.md)\nSummary: Ready.\nNext: Execute.\n"
            "Handoff: 2026-12-15T12:00:00+02:00 | CHATGPT -> CODEX\n"
        )

    def errors(self, text):
        return module.validate(text, self.root)

    def test_ready(self):
        self.assertEqual(self.errors(self.valid), [])

    def test_terminal_and_idle(self):
        result = self.valid.replace("READY", "PARTIAL").replace(
            "Owner: CODEX", "Owner: CHATGPT").replace("CHATGPT -> CODEX", "CODEX -> CHATGPT")
        self.assertEqual(self.errors(result), [])
        idle = self.valid.replace("READY", "IDLE").replace(
            "Owner: CODEX", "Owner: USER").replace("[P](packet.md)", "NONE").replace(
            "CHATGPT -> CODEX", "CHATGPT -> USER")
        self.assertEqual(self.errors(idle), [])

    def test_reject_wrong_actor(self):
        self.assertTrue(self.errors(self.valid.replace("Owner: CODEX", "Owner: CHATGPT")))
        self.assertTrue(self.errors(self.valid.replace("CHATGPT -> CODEX", "CODEX -> CODEX")))

    def test_reject_invalid_time_or_sequence(self):
        self.assertTrue(self.errors(self.valid.replace("+02:00", "+03:00")))
        self.assertTrue(self.errors(self.valid.replace("2026-12-15", "2026-02-31")))
        self.assertTrue(self.errors(self.valid.replace("Sequence: 1", "Sequence: 0")))

    def test_reject_length_and_links(self):
        self.assertTrue(self.errors(self.valid.replace("Ready.", "word " * 101)))
        self.assertTrue(self.errors(self.valid.replace("record.md", "missing.md")))
        self.assertTrue(self.errors(self.valid + "Historical notes\n"))

if __name__ == "__main__":
    unittest.main()
